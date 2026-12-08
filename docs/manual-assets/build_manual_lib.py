"""Helper library untuk membangun Manual Book TPQ Hidayatul Mubtadiin.

Menghasilkan DOCX A4 dengan sampul penuh, penomoran halaman romawi/arab,
header/footer, tabel bergaya, callout, dan caption bernomor otomatis (SEQ).
"""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

# ---------------------------------------------------------------- konstanta

PAGE_W = Cm(21.0)
PAGE_H = Cm(29.7)
MARGIN_L = Cm(2.3)
MARGIN_R = Cm(2.3)
MARGIN_T = Cm(2.3)
MARGIN_B = Cm(2.0)
CONTENT_W = 16.4  # cm

INK = RGBColor(0x24, 0x2D, 0x27)
DARK = RGBColor(0x12, 0x28, 0x1D)
GREEN = RGBColor(0x1F, 0x4D, 0x3A)
MID = RGBColor(0x2E, 0x6B, 0x50)
GOLD = RGBColor(0x9A, 0x76, 0x33)
GOLD_LIGHT = RGBColor(0xC8, 0xA5, 0x5C)
MUTED = RGBColor(0x6E, 0x77, 0x70)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0x9E, 0x3B, 0x2B)
LINE_HEX = "D9D2C2"
SAND_HEX = "F8F6EF"
CREAM_HEX = "F7F4EC"
GREEN_TINT_HEX = "EDF4EF"
GOLD_TINT_HEX = "FBF4E4"
RED_TINT_HEX = "FBEEEA"

FONT_BODY = "Calibri"
FONT_DISPLAY = "Calibri Light"
FONT_MONO = "Consolas"


def _set_run_font(run, name=FONT_BODY, size=None, bold=None, italic=None, color=None):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color


def _run_spacing(run, points=1.5):
    rpr = run._element.get_or_add_rPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), str(int(points * 20)))
    rpr.append(spacing)


def _shade(cell, hex_fill):
    tcpr = cell._tc.get_or_add_tcPr()
    for old in tcpr.findall(qn("w:shd")):
        tcpr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcpr.append(shd)


def _cell_margins(cell, top=60, bottom=60, left=110, right=110):
    tcpr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, value in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement(f"w:{tag}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tcpr.append(mar)


def _cell_borders(cell, color="D9D2C2", sz=4, sides=("top", "left", "bottom", "right"), left_highlight=None):
    tcpr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        node = OxmlElement(f"w:{side}")
        if side in sides:
            node.set(qn("w:val"), "single")
            node.set(qn("w:sz"), str(sz))
            node.set(qn("w:space"), "0")
            node.set(qn("w:color"), left_highlight if (side == "left" and left_highlight) else color)
        else:
            node.set(qn("w:val"), "nil")
        borders.append(node)
    tcpr.append(borders)


def _table_borders(table, color=LINE_HEX, sz=4):
    tblpr = table._tbl.tblPr
    for old in tblpr.findall(qn("w:tblBorders")):
        tblpr.remove(old)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), str(sz))
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)
        borders.append(node)
    tblpr.append(borders)


def _table_width(table, cm):
    tblpr = table._tbl.tblPr
    width = OxmlElement("w:tblW")
    width.set(qn("w:w"), str(int(cm / 2.54 * 1440)))
    width.set(qn("w:type"), "dxa")
    tblpr.append(width)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblpr.append(layout)


def _repeat_header(row):
    trpr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    trpr.append(header)


def _cant_split(row):
    trpr = row._tr.get_or_add_trPr()
    node = OxmlElement("w:cantSplit")
    node.set(qn("w:val"), "true")
    trpr.append(node)


def _para_border(paragraph, side="bottom", color=LINE_HEX, sz=6, space=4):
    ppr = paragraph._p.get_or_add_pPr()
    borders = ppr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        ppr.append(borders)
    node = OxmlElement(f"w:{side}")
    node.set(qn("w:val"), "single")
    node.set(qn("w:sz"), str(sz))
    node.set(qn("w:space"), str(space))
    node.set(qn("w:color"), color)
    borders.append(node)


def _page_field(paragraph, instr, placeholder="1", size=8.5, color=MUTED, bold=False):
    r1 = paragraph.add_run()
    _set_run_font(r1, size=size, color=color, bold=bold)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    r1._r.append(begin)

    r2 = paragraph.add_run()
    _set_run_font(r2, size=size, color=color, bold=bold)
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = instr
    r2._r.append(instr_el)

    r3 = paragraph.add_run()
    _set_run_font(r3, size=size, color=color, bold=bold)
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    r3._r.append(sep)

    r4 = paragraph.add_run(placeholder)
    _set_run_font(r4, size=size, color=color, bold=bold)

    r5 = paragraph.add_run()
    _set_run_font(r5, size=size, color=color, bold=bold)
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    r5._r.append(end)


class Manual:
    """Pembangun dokumen manual."""

    def __init__(self, assets: Path):
        self.assets = assets
        self.doc = Document()
        self.figure_no = 0
        self.table_no = 0
        self._setup_styles()
        self._setup_core_properties()
        self._setup_first_section()

    # ------------------------------------------------------------ setup

    def _setup_core_properties(self):
        cp = self.doc.core_properties
        cp.title = "Manual Book Website & Sistem Informasi TPQ Hidayatul Mubtadiin"
        cp.subject = "Panduan penggunaan website dan dashboard admin TPQ"
        cp.author = "Tim AXORA"
        cp.last_modified_by = "Tim AXORA"
        cp.category = "Manual Book"
        cp.keywords = "TPQ, Hidayatul Mubtadiin, manual, website, dashboard, admin"
        cp.comments = "Panduan resmi penggunaan website dan panel admin TPQ Hidayatul Mubtadiin."
        cp.language = "id-ID"

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = FONT_BODY
        normal.font.size = Pt(10.5)
        normal.font.color.rgb = INK
        rpr = normal.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.insert(0, rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(attr), FONT_BODY)
        pf = normal.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(5)
        pf.line_spacing = 1.16
        pf.widow_control = True

        h1 = styles["Heading 1"]
        h1.font.name = FONT_DISPLAY
        h1.font.size = Pt(21)
        h1.font.bold = True
        h1.font.color.rgb = DARK
        h1.paragraph_format.space_before = Pt(0)
        h1.paragraph_format.space_after = Pt(7)
        h1.paragraph_format.line_spacing = 1.0
        h1.paragraph_format.keep_with_next = True

        h2 = styles["Heading 2"]
        h2.font.name = FONT_DISPLAY
        h2.font.size = Pt(13.5)
        h2.font.bold = True
        h2.font.color.rgb = GREEN
        h2.paragraph_format.space_before = Pt(15)
        h2.paragraph_format.space_after = Pt(4)
        h2.paragraph_format.line_spacing = 1.05
        h2.paragraph_format.keep_with_next = True

        h3 = styles["Heading 3"]
        h3.font.name = FONT_BODY
        h3.font.size = Pt(10.8)
        h3.font.bold = True
        h3.font.color.rgb = MID
        h3.paragraph_format.space_before = Pt(10)
        h3.paragraph_format.space_after = Pt(2)
        h3.paragraph_format.line_spacing = 1.05
        h3.paragraph_format.keep_with_next = True

        for name, size in (("Heading 1", 21), ("Heading 2", 13.5), ("Heading 3", 10.8)):
            style = styles[name]
            rpr = style.element.get_or_add_rPr()
            rfonts = rpr.find(qn("w:rFonts"))
            if rfonts is None:
                rfonts = OxmlElement("w:rFonts")
                rpr.insert(0, rfonts)
            font_name = FONT_DISPLAY if name != "Heading 3" else FONT_BODY
            for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rfonts.set(qn(attr), font_name)

        # Caption
        try:
            caption = styles.add_style("Caption", WD_STYLE_TYPE.PARAGRAPH)
        except ValueError:
            caption = styles["Caption"]
        caption.base_style = styles["Normal"]
        caption.font.name = FONT_BODY
        caption.font.size = Pt(8.5)
        caption.font.italic = True
        caption.font.color.rgb = MUTED
        caption.paragraph_format.space_before = Pt(2)
        caption.paragraph_format.space_after = Pt(9)
        caption.paragraph_format.line_spacing = 1.05
        caption.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        caption.paragraph_format.keep_together = True

        # TOC styles (dipakai Word saat memperbarui field)
        for level, size, bold, before, after in ((1, 10, True, 7, 1), (2, 9.3, False, 0, 0)):
            try:
                style = styles.add_style(f"TOC {level}", WD_STYLE_TYPE.PARAGRAPH)
            except ValueError:
                style = styles[f"TOC {level}"]
            style.base_style = styles["Normal"]
            style.font.name = FONT_BODY
            style.font.size = Pt(size)
            style.font.bold = bold
            style.font.color.rgb = INK
            style.paragraph_format.space_before = Pt(before)
            style.paragraph_format.space_after = Pt(after)
            style.paragraph_format.line_spacing = 1.0
            style.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), alignment=2, leader=1)

        try:
            tof = styles.add_style("Table of Figures", WD_STYLE_TYPE.PARAGRAPH)
        except ValueError:
            tof = styles["Table of Figures"]
        tof.base_style = styles["Normal"]
        tof.font.name = FONT_BODY
        tof.font.size = Pt(9.3)
        tof.font.color.rgb = INK
        tof.paragraph_format.space_before = Pt(0)
        tof.paragraph_format.space_after = Pt(1)
        tof.paragraph_format.line_spacing = 1.0
        tof.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), alignment=2, leader=1)

        # List bullet
        bullet = styles["List Bullet"]
        bullet.font.name = FONT_BODY
        bullet.font.size = Pt(10.2)
        bullet.font.color.rgb = INK
        bullet.paragraph_format.space_before = Pt(0)
        bullet.paragraph_format.space_after = Pt(2.5)
        bullet.paragraph_format.line_spacing = 1.14
        bullet.paragraph_format.left_indent = Cm(0.62)
        bullet.paragraph_format.first_line_indent = Cm(-0.32)

        # Kicker
        kicker = styles.add_style("Manual Kicker", WD_STYLE_TYPE.PARAGRAPH)
        kicker.base_style = styles["Normal"]
        kicker.font.name = FONT_BODY
        kicker.font.size = Pt(8)
        kicker.font.bold = True
        kicker.font.all_caps = True
        kicker.font.color.rgb = GOLD
        kicker.paragraph_format.space_before = Pt(0)
        kicker.paragraph_format.space_after = Pt(2)
        kicker.paragraph_format.line_spacing = 1.0

        # update fields saat dokumen dibuka
        settings = self.doc.settings.element
        for old in settings.findall(qn("w:updateFields")):
            settings.remove(old)
        upd = OxmlElement("w:updateFields")
        upd.set(qn("w:val"), "true")
        settings.append(upd)

    def _setup_first_section(self):
        section = self.doc.sections[0]
        section.page_width = PAGE_W
        section.page_height = PAGE_H
        section.left_margin = Cm(0)
        section.right_margin = Cm(0)
        section.top_margin = Cm(0)
        section.bottom_margin = Cm(0)
        section.header_distance = Cm(0)
        section.footer_distance = Cm(0)
        section.header.is_linked_to_previous = False
        section.footer.is_linked_to_previous = False
        self._blank_header_footer(section)

    def _blank_header_footer(self, section):
        for part in (section.header, section.footer):
            for p in list(part.paragraphs):
                p._p.getparent().remove(p._p)
            p = part.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            ppr = p._p.get_or_add_pPr()
            mark = OxmlElement("w:rPr")
            size = OxmlElement("w:sz")
            size.set(qn("w:val"), "2")
            mark.append(size)
            ppr.append(mark)

    # ------------------------------------------------------------ halaman

    def _trim_break_paragraph(self):
        """Section break paragraph tidak boleh menambah tinggi halaman."""
        para = self.doc.paragraphs[-1]
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        para.paragraph_format.line_spacing = Pt(1)
        rpr = para._p.get_or_add_pPr()
        # pastikan tanda paragraf memakai ukuran 1 pt
        r = OxmlElement("w:r")
        rpr_run = OxmlElement("w:rPr")
        size = OxmlElement("w:sz")
        size.set(qn("w:val"), "2")
        rpr_run.append(size)
        r.append(rpr_run)
        para._p.append(r)

    def new_section(self, margins=True, roman=False, start=None, header=False, footer=None):
        section = self.doc.add_section(WD_SECTION.NEW_PAGE)
        section.page_width = PAGE_W
        section.page_height = PAGE_H
        if margins:
            section.left_margin = MARGIN_L
            section.right_margin = MARGIN_R
            section.top_margin = MARGIN_T
            section.bottom_margin = MARGIN_B
            section.header_distance = Cm(1.05)
            section.footer_distance = Cm(0.85)
        else:
            for attr in ("left_margin", "right_margin", "top_margin", "bottom_margin", "header_distance", "footer_distance"):
                setattr(section, attr, Cm(0))

        # page number format
        sectpr = section._sectPr
        for old in sectpr.findall(qn("w:pgNumType")):
            sectpr.remove(old)
        if roman or start is not None:
            node = OxmlElement("w:pgNumType")
            if roman:
                node.set(qn("w:fmt"), "lowerRoman")
            if start is not None:
                node.set(qn("w:start"), str(start))
            sectpr.append(node)

        section.header.is_linked_to_previous = False
        section.footer.is_linked_to_previous = False
        self._trim_break_paragraph()

        if not header:
            self._blank_header_footer(section)
        if footer is not None:
            self._footer(section, footer)
        elif header:
            for p in list(section.footer.paragraphs):
                p._p.getparent().remove(p._p)
            section.footer.add_paragraph()
        return section

    def _footer(self, section, mode):
        footer = section.footer
        for p in list(footer.paragraphs):
            p._p.getparent().remove(p._p)
        p = footer.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        if mode == "front":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _page_field(p, " PAGE ", "i", size=9, color=MUTED)
        elif mode == "main":
            p.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), alignment=2)
            run = p.add_run("Manual Book Website TPQ Hidayatul Mubtadi'in  ·  Versi 1.0")
            _set_run_font(run, size=7.8, color=MUTED)
            p.add_run("\t")
            run = p.add_run("Halaman ")
            _set_run_font(run, size=7.8, color=MUTED)
            _page_field(p, " PAGE ", "1", size=7.8, color=INK, bold=True)
            run = p.add_run(" dari ")
            _set_run_font(run, size=7.8, color=MUTED)
            _page_field(p, " NUMPAGES ", "1", size=7.8, color=INK, bold=True)
            _para_border(p, "top", LINE_HEX, 4, 5)

    def set_main_header(self, section):
        header = section.header
        for p in list(header.paragraphs):
            p._p.getparent().remove(p._p)
        p = header.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_W), alignment=2)
        left = p.add_run("MANUAL BOOK  ·  WEBSITE & SISTEM INFORMASI")
        _set_run_font(left, size=7.6, bold=True, color=GOLD)
        _run_spacing(left, 1.2)
        p.add_run("\t")
        right = p.add_run("TPQ HIDAYATUL MUBTADI'IN")
        _set_run_font(right, size=7.6, bold=True, color=MUTED)
        _run_spacing(right, 1.2)
        _para_border(p, "bottom", LINE_HEX, 5, 4)

    # ------------------------------------------------------------ blok teks

    def p(self, text="", size=10.5, color=INK, bold=False, italic=False, align=None,
          space_before=0, space_after=5, line=1.18, keep_next=False, indent=None):
        paragraph = self.doc.add_paragraph()
        if text:
            run = paragraph.add_run(text)
            _set_run_font(run, size=size, color=color, bold=bold, italic=italic)
        pf = paragraph.paragraph_format
        pf.space_before = Pt(space_before)
        pf.space_after = Pt(space_after)
        pf.line_spacing = line
        pf.keep_with_next = keep_next
        if indent is not None:
            pf.left_indent = Cm(indent)
        if align == "center":
            pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == "right":
            pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif align == "justify":
            pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        return paragraph

    def lead(self, text):
        paragraph = self.doc.add_paragraph()
        run = paragraph.add_run(text)
        _set_run_font(run, size=11.5, color=GREEN, italic=False)
        pf = paragraph.paragraph_format
        pf.space_before = Pt(2)
        pf.space_after = Pt(9)
        pf.line_spacing = 1.28
        _para_border(paragraph, "left", "B3924F", 12, 8)
        pf.left_indent = Cm(0.45)
        return paragraph

    def h1(self, text, kicker=None, page_break=True, rule=True):
        if page_break:
            self.doc.add_page_break()
        if kicker:
            k = self.p(kicker, size=8, color=GOLD, bold=True, space_after=1, line=1.0)
            for run in k.runs:
                run.font.all_caps = True
                _run_spacing(run, 2.2)
        paragraph = self.doc.add_heading(level=1)
        run = paragraph.add_run(text)
        _set_run_font(run, FONT_DISPLAY, 21, bold=True, color=DARK)
        if rule:
            _para_border(paragraph, "bottom", "B3924F", 8, 7)
        return paragraph

    def front_title(self, text, page_break=True, kicker=None):
        """Judul halaman pendahuluan yang tidak masuk daftar isi."""
        if page_break:
            self.doc.add_page_break()
        if kicker:
            k = self.p(kicker, size=8, color=GOLD, bold=True, space_after=1, line=1.0)
            for run in k.runs:
                run.font.all_caps = True
                _run_spacing(run, 2.2)
        paragraph = self.doc.add_paragraph()
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(7)
        paragraph.paragraph_format.line_spacing = 1.0
        paragraph.paragraph_format.keep_with_next = True
        run = paragraph.add_run(text)
        _set_run_font(run, FONT_DISPLAY, 21, bold=True, color=DARK)
        _para_border(paragraph, "bottom", "B3924F", 8, 7)
        return paragraph

    def h2(self, text):
        paragraph = self.doc.add_heading(level=2)
        run = paragraph.add_run(text)
        _set_run_font(run, FONT_DISPLAY, 13.5, bold=True, color=GREEN)
        return paragraph

    def h3(self, text):
        paragraph = self.doc.add_heading(level=3)
        run = paragraph.add_run(text)
        _set_run_font(run, FONT_BODY, 10.8, bold=True, color=MID)
        return paragraph

    def bullets(self, items, size=10.2, space_after=2.2):
        for item in items:
            paragraph = self.doc.add_paragraph(style="List Bullet")
            if isinstance(item, tuple):
                lead, rest = item
                run = paragraph.add_run(lead)
                _set_run_font(run, size=size, bold=True, color=GREEN)
                run = paragraph.add_run(rest)
                _set_run_font(run, size=size, color=INK)
            else:
                run = paragraph.add_run(item)
                _set_run_font(run, size=size, color=INK)
            paragraph.paragraph_format.space_after = Pt(space_after)

    def ordered(self, items, size=10.2):
        for index, item in enumerate(items, start=1):
            paragraph = self.doc.add_paragraph()
            pf = paragraph.paragraph_format
            pf.left_indent = Cm(0.95)
            pf.first_line_indent = Cm(-0.95)
            pf.space_before = Pt(0)
            pf.space_after = Pt(3.5)
            pf.line_spacing = 1.16
            pf.tab_stops.add_tab_stop(Cm(0.85), alignment=0)
            num = paragraph.add_run(f"{index}.")
            _set_run_font(num, size=size, bold=True, color=MID)
            paragraph.add_run("\t")
            if isinstance(item, tuple):
                lead, rest = item
                run = paragraph.add_run(lead)
                _set_run_font(run, size=size, bold=True, color=INK)
                run = paragraph.add_run(rest)
                _set_run_font(run, size=size, color=INK)
            else:
                run = paragraph.add_run(item)
                _set_run_font(run, size=size, color=INK)

    def callout(self, kind, title, text):
        palette = {
            "note": (CREAM_HEX, GOLD, "CATATAN"),
            "tip": (GREEN_TINT_HEX, MID, "TIPS"),
            "warn": (RED_TINT_HEX, RED, "PERINGATAN"),
            "important": (GOLD_TINT_HEX, GOLD, "PENTING"),
        }
        fill, accent, default_title = palette[kind]
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_width(table, CONTENT_W)
        table.autofit = False
        cell = table.cell(0, 0)
        cell.width = Cm(CONTENT_W)
        _shade(cell, fill)
        _cell_borders(cell, sides=("left",), sz=24, left_highlight="%02X%02X%02X" % (accent[0], accent[1], accent[2]))
        _cell_margins(cell, 110, 110, 170, 150)
        _cant_split(table.rows[0])
        p1 = cell.paragraphs[0]
        p1.paragraph_format.space_before = Pt(0)
        p1.paragraph_format.space_after = Pt(2)
        p1.paragraph_format.line_spacing = 1.0
        run = p1.add_run(title or default_title)
        _set_run_font(run, size=8, bold=True, color=accent)
        run.font.all_caps = True
        _run_spacing(run, 1.6)

        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.2
        run = p2.add_run(text)
        _set_run_font(run, size=9.3, color=INK)
        self.p("", space_after=2)
        return table

    def quote(self, text, source):
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_width(table, CONTENT_W)
        cell = table.cell(0, 0)
        cell.width = Cm(CONTENT_W)
        _shade(cell, SAND_HEX)
        _cell_borders(cell, sides=("left",), sz=20, left_highlight="B3924F")
        _cell_margins(cell, 150, 150, 220, 180)
        _cant_split(table.rows[0])
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(text)
        _set_run_font(run, FONT_DISPLAY, 12.5, italic=True, color=DARK)
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_after = Pt(0)
        run = p2.add_run(source)
        _set_run_font(run, size=8, bold=True, color=GOLD)
        run.font.all_caps = True
        _run_spacing(run, 1.4)
        self.p("", space_after=2)

    def code(self, text):
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        _table_width(table, CONTENT_W)
        cell = table.cell(0, 0)
        cell.width = Cm(CONTENT_W)
        _shade(cell, "1E2621")
        _cell_borders(cell, sides=(), sz=0)
        _cell_margins(cell, 110, 110, 160, 160)
        _cant_split(table.rows[0])
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        _set_run_font(run, FONT_MONO, 8.2, color=RGBColor(0xE8, 0xEF, 0xE7))
        self.p("", space_after=2)

    # ------------------------------------------------------------ tabel

    def _caption(self, label, text, keep_next=True):
        paragraph = self.doc.add_paragraph(style="Caption")
        run = paragraph.add_run(f"{label} ")
        _set_run_font(run, size=8.5, italic=True, color=MUTED)
        _page_field(paragraph, f" SEQ {label} \\* ARABIC ", "1", size=8.5, color=MUTED)
        run = paragraph.add_run(f". {text}")
        _set_run_font(run, size=8.5, italic=True, color=MUTED)
        paragraph.paragraph_format.keep_with_next = keep_next
        return paragraph

    def table(self, headers, rows, widths, caption=None, size=8.8, header_size=8.2,
              align=None, zebra=True, first_col_bold=False, caption_above=True):
        if caption:
            self._caption("Tabel", caption)
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        _table_width(table, sum(widths))
        _table_borders(table)

        header = table.rows[0]
        _repeat_header(header)
        _cant_split(header)
        for idx, title in enumerate(headers):
            cell = header.cells[idx]
            cell.width = Cm(widths[idx])
            _shade(cell, "12281D")
            _cell_margins(cell, 70, 70, 105, 105)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.02
            run = p.add_run(title)
            _set_run_font(run, size=header_size, bold=True, color=WHITE)
            if align and idx < len(align) and align[idx] == "center":
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for row_index, row in enumerate(rows):
            cells = table.add_row().cells
            _cant_split(table.rows[-1])
            for idx, value in enumerate(row):
                cell = cells[idx]
                cell.width = Cm(widths[idx])
                if zebra and row_index % 2 == 1:
                    _shade(cell, SAND_HEX)
                _cell_margins(cell, 65, 65, 105, 105)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.1
                parts = str(value).split("\n")
                for part_index, part in enumerate(parts):
                    if part_index > 0:
                        p.add_run().add_break()
                    bold = first_col_bold and idx == 0
                    run = p.add_run(part)
                    _set_run_font(run, size=size, color=INK, bold=bold)
                if align and idx < len(align) and align[idx] == "center":
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        self.p("", space_after=1)
        return table

    def kv_table(self, rows, widths=(4.4, 12.0), caption=None, header=("Bagian", "Keterangan"), size=9):
        return self.table(list(header), rows, list(widths), caption=caption, size=size, first_col_bold=True)

    # ------------------------------------------------------------ gambar

    def _image_paragraph(self, path, width, parent=None):
        paragraph = parent.add_paragraph() if parent is not None else self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(4)
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.keep_with_next = True
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run()
        run.add_picture(str(path), width=Cm(width))
        return paragraph

    def _caption_in(self, container, text):
        paragraph = container.add_paragraph(style="Caption")
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(1)
        paragraph.paragraph_format.space_after = Pt(8)
        run = paragraph.add_run("Gambar ")
        _set_run_font(run, size=8.5, italic=True, color=MUTED)
        _page_field(paragraph, " SEQ Gambar \\* ARABIC ", "1", size=8.5, color=MUTED)
        run = paragraph.add_run(f". {text}")
        _set_run_font(run, size=8.5, italic=True, color=MUTED)
        return paragraph

    def figure(self, filename, caption, width=CONTENT_W, subdir="screens"):
        path = self.assets / subdir / filename
        self._image_paragraph(path, width)
        self._caption_in(self.doc, caption)

    def figure_pair(self, items, width_each=7.7, caption_each=True):
        """items: [(filename, caption, subdir), ...] maksimal 3."""
        table = self.doc.add_table(rows=1, cols=len(items))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        _table_width(table, CONTENT_W)
        for idx, (filename, caption, subdir) in enumerate(items):
            cell = table.cell(0, idx)
            cell.width = Cm(CONTENT_W / len(items))
            _cell_borders(cell, sides=(), sz=0)
            _cell_margins(cell, 20, 20, 40, 40)
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.space_before = Pt(2)
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.0
            run = paragraph.add_run()
            run.add_picture(str(self.assets / subdir / filename), width=Cm(width_each))
            if caption_each:
                self._caption_in(cell, caption)
        _cant_split(table.rows[0])
        self.p("", space_after=2)

    # ------------------------------------------------------------ sampul

    def full_page_image(self, filename, subdir="figures"):
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        # kecilkan metrik baris agar gambar menempel ke tepi halaman
        ppr = paragraph._p.get_or_add_pPr()
        mark = OxmlElement("w:rPr")
        size = OxmlElement("w:sz")
        size.set(qn("w:val"), "2")
        mark.append(size)
        ppr.append(mark)
        run = paragraph.add_run()
        run.font.size = Pt(1)
        run.add_picture(str(self.assets / subdir / filename), width=Cm(20.97), height=Cm(29.66))

    # ------------------------------------------------------------ field

    def toc(self, instr, placeholder, note=None):
        paragraph = self.doc.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.05
        _page_field(paragraph, instr, placeholder, size=9.3, color=INK)
        if note:
            self.p(note, size=8, italic=True, color=MUTED, space_after=6)

    def save(self, path):
        _reorder_document(self.doc)
        self.doc.save(str(path))


# ---------------------------------------------------------------- normalisasi XML

_ORDERS = {
    "rPr": [
        "rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike", "dstrike",
        "outline", "shadow", "emboss", "imprint", "noProof", "snapToGrid", "vanish", "webHidden",
        "color", "spacing", "w", "kern", "position", "sz", "szCs", "highlight", "u", "effect",
        "bdr", "shd", "fitText", "vertAlign", "rtl", "cs", "em", "lang", "eastAsianLayout",
        "specVanish", "oMath",
    ],
    "pPr": [
        "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
        "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
        "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
        "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap",
        "jc", "textDirection", "textAlignment", "textboxTightWrap", "outlineLvl", "divId",
        "cnfStyle", "rPr", "sectPr", "pPrChange",
    ],
    "tblPr": [
        "tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
        "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd",
        "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription", "tblPrChange",
    ],
    "tcPr": [
        "cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd", "noWrap",
        "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark", "headers", "cellIns",
        "cellDel", "cellMerge", "tcPrChange",
    ],
    "trPr": [
        "cnfStyle", "divId", "gridBefore", "gridAfter", "wBefore", "wAfter", "cantSplit",
        "trHeight", "tblHeader", "tblCellSpacing", "jc", "hidden", "ins", "del", "trPrChange",
    ],
    "sectPr": [
        "headerReference", "footerReference", "footnotePr", "endnotePr", "type", "pgSz", "pgMar",
        "paperSrc", "pgBorders", "lnNumType", "pgNumType", "cols", "formProt", "vAlign",
        "noEndnote", "titlePg", "textDirection", "bidi", "rtlGutter", "docGrid",
        "printerSettings", "sectPrChange",
    ],
}

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _reorder(element, order):
    index = {name: i for i, name in enumerate(order)}
    children = list(element)
    children.sort(key=lambda node: index.get(node.tag.replace(_W, ""), len(order)))
    for child in children:
        element.remove(child)
        element.append(child)


def _reorder_document(doc):
    roots = [doc.element.body]
    for section in doc.sections:
        roots.append(section.header._element)
        roots.append(section.footer._element)
    for root in roots:
        for local, order in _ORDERS.items():
            for element in root.iter(f"{_W}{local}"):
                _reorder(element, order)
