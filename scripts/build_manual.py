"""
Build manual book TPQ Hidayatul Mubtadiin
Menghasilkan: docs/MANUAL_BOOK.pdf dan docs/MANUAL_BOOK.docx
"""

import re
from pathlib import Path

# ─── Konten manual ─────────────────────────────────────────────────────────

TITLE   = "Manual Book Website"
SUBTITLE = "TPQ Hidayatul Mubtadiin"
VERSION  = "Versi 1.0"
LOCATION = "Tlogohaji, Sumberrejo, Bojonegoro"

CONTENT = [
    # (tipe, teks)  tipe: h1 | h2 | h3 | p | table_header | table_row | note | li | spacer
    ("h1", "1. Pendahuluan"),
    ("p",  "Website TPQ Hidayatul Mubtadiin adalah website resmi Taman Pendidikan Al-Qur'an Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro. Website ini dibangun untuk dua keperluan:"),
    ("h3", "Untuk masyarakat umum:"),
    ("li", "Menampilkan profil dan informasi TPQ"),
    ("li", "Memperlihatkan dokumentasi kegiatan"),
    ("li", "Menyediakan akses pendaftaran santri baru"),
    ("li", "Menampilkan kontak dan lokasi TPQ"),
    ("h3", "Untuk pengelola TPQ (admin):"),
    ("li", "Mengelola seluruh konten website tanpa perlu keahlian pemrograman"),
    ("li", "Menyimpan dan mengelola data pengajar, santri, dan kelas"),
    ("li", "Memperbarui informasi pendaftaran dan kontak"),
    ("li", "Menambah dokumentasi kegiatan"),
    ("note", "Semua perubahan yang dilakukan admin langsung tampil di website tanpa perlu proses tambahan."),
    ("spacer", ""),

    ("h1", "2. Struktur Website"),
    ("p",  "Website terdiri dari dua area utama:"),
    ("table_header", ["Area", "Alamat URL", "Siapa yang Mengakses"]),
    ("table_row",    ["Beranda publik", "[url]/", "Semua pengunjung"]),
    ("table_row",    ["Halaman Informasi", "[url]/informasi", "Semua pengunjung"]),
    ("table_row",    ["Halaman Profil", "[url]/profil", "Semua pengunjung"]),
    ("table_row",    ["Login admin", "[url]/login", "Pengelola TPQ"]),
    ("table_row",    ["Panel admin", "[url]/admin", "Pengelola TPQ (harus login)"]),
    ("spacer", ""),

    ("h1", "3. Halaman Publik"),
    ("p",  "Halaman publik dapat diakses oleh siapa saja tanpa perlu login. Di setiap halaman terdapat navigasi atas (Header), bagian bawah (Footer), dan tombol WhatsApp mengambang di sudut kanan bawah."),

    ("h2", "3.1 Beranda"),
    ("p",  "Halaman utama yang pertama dilihat pengunjung. Berisi beberapa bagian:"),
    ("h3", "Hero (Sambutan Utama)"),
    ("p",  "Bagian paling atas dengan foto latar, teks sambutan singkat, dan dua tombol: Daftar sekarang dan Kenali pengajar kami. Di bawah tombol terdapat angka statistik yang diperbarui otomatis: jumlah santri, kelas, dan pengajar."),
    ("h3", "Keunggulan TPQ"),
    ("p",  "Empat poin keunggulan: Bimbingan bertahap, Kelas kecil & terarah, Adab & pembiasaan, Laporan perkembangan."),
    ("h3", "Tentang Kami"),
    ("p",  "Foto dan deskripsi singkat tentang visi dan suasana belajar di TPQ."),
    ("h3", "Program & Kelas"),
    ("p",  "Daftar kelas yang tersedia beserta jumlah santri di masing-masing kelas. Data diambil langsung dari database."),
    ("h3", "Alur Pendampingan"),
    ("p",  "Empat langkah proses belajar: Pendaftaran → Pemetaan kemampuan → Pembiasaan harian → Evaluasi & laporan."),
    ("h3", "Momen Terbaru"),
    ("p",  "Tiga dokumentasi kegiatan terbaru yang diambil dari database."),
    ("spacer", ""),

    ("h2", "3.2 Informasi"),
    ("h3", "Galeri Dokumentasi Kegiatan"),
    ("p",  "Semua foto kegiatan yang sudah ditambahkan admin ditampilkan dalam bentuk grid. Klik salah satu foto untuk membuka tampilan lebih besar (lightbox). Di dalam lightbox, gunakan panah kiri/kanan untuk berpindah antar foto atau tekan tombol silang (×) untuk menutup."),
    ("h3", "Penerimaan Santri Baru"),
    ("p",  "Dua tombol aksi: Daftar sekarang (membuka link pendaftaran) dan Hubungi kami (membuka WhatsApp). Alamat fisik TPQ juga ditampilkan untuk calon wali santri yang ingin datang langsung."),
    ("note", "Bagian ini bisa diakses langsung dari halaman lain melalui tautan yang berakhiran #pendaftaran."),
    ("spacer", ""),

    ("h2", "3.3 Profil"),
    ("h3", "Tim Pengajar"),
    ("p",  "Daftar semua pengajar yang terdaftar, ditampilkan dengan avatar inisial, nama lengkap, dan jabatan."),
    ("h3", "Kelas & Santri"),
    ("p",  "Tabel semua kelas beserta keterangan, jumlah santri, dan bar progres visual yang menunjukkan perbandingan jumlah santri antar kelas."),
    ("spacer", ""),

    ("h1", "4. Masuk ke Panel Admin"),
    ("p",  "Panel admin hanya dapat diakses oleh pengelola TPQ yang memiliki akun."),
    ("h3", "Langkah masuk:"),
    ("li", "Buka browser dan kunjungi [url-website]/login"),
    ("li", "Masukkan Username dan Password"),
    ("li", "Klik tombol Masuk ke dashboard"),
    ("li", "Jika berhasil, Anda akan diarahkan ke halaman Ringkasan admin"),
    ("p",  "Jika username atau password salah, akan muncul pesan kesalahan berwarna merah. Periksa kembali username dan password Anda."),
    ("note", "Penting: Setiap kali menutup browser atau me-refresh halaman, Anda akan diminta login kembali. Ini adalah fitur keamanan yang disengaja."),
    ("spacer", ""),

    ("h1", "5. Panel Admin — Navigasi"),
    ("p",  "Setelah berhasil masuk, Anda akan melihat tampilan panel admin dengan sidebar navigasi di sebelah kiri."),
    ("h2", "Navigasi Sidebar — Grup Konten"),
    ("table_header", ["Menu", "Fungsi"]),
    ("table_row",    ["Ringkasan", "Tampilan ikhtisar semua data dan pintasan cepat"]),
    ("table_row",    ["Beranda", "Edit foto dan deskripsi halaman depan website"]),
    ("table_row",    ["Informasi", "Kelola kegiatan dan pengaturan kontak/pendaftaran"]),
    ("table_row",    ["Profil", "Kelola data pengajar dan kelas"]),
    ("h2", "Navigasi Sidebar — Grup Sistem"),
    ("table_header", ["Menu", "Fungsi"]),
    ("table_row",    ["Data", "Lihat dan kelola semua data pengajar dan santri"]),
    ("table_row",    ["Akun", "Ubah username dan password admin"]),
    ("h3", "Mobile"),
    ("p",  "Di perangkat mobile, sidebar tersembunyi secara default. Ketuk ikon menu (☰) di pojok kiri atas untuk membukanya. Ketuk area gelap di luar sidebar untuk menutupnya."),
    ("spacer", ""),

    ("h1", "6. Ringkasan (Dashboard)"),
    ("p",  "Halaman pertama yang muncul setelah login. Berisi gambaran umum kondisi TPQ."),
    ("li", "Sapaan personalisasi — nama admin, tanggal hari ini, ringkasan data"),
    ("li", "Statistik 4 kartu — jumlah Pengajar, Santri, Kelas, dan Kegiatan"),
    ("li", "Sebaran santri per kelas — diagram batang horizontal"),
    ("li", "Aksi cepat — pintasan ke Tambah pengajar, Santri, Kegiatan, dan Perbarui akun"),
    ("li", "Kegiatan terbaru — 3 kegiatan terakhir beserta thumbnail dan tombol edit"),
    ("li", "Tim pengajar — 4 pengajar yang terdaftar"),
    ("spacer", ""),

    ("h1", "7. Kelola Beranda"),
    ("p",  "Menu: Beranda | URL: /admin/beranda"),
    ("p",  "Halaman ini digunakan untuk mengedit dua seksi utama pada halaman depan website."),
    ("h2", "Seksi 01 — Bagian Utama (Hero)"),
    ("h3", "Foto bagian:"),
    ("li", "Klik area foto atau seret file gambar ke dalamnya"),
    ("li", "Pilih file JPG atau PNG dari komputer Anda"),
    ("li", "Gambar akan dikompres otomatis"),
    ("li", "Disarankan menggunakan foto dengan rasio lanskap"),
    ("h3", "Deskripsi:"),
    ("li", "Tulis 2–4 kalimat singkat yang menggambarkan suasana belajar di TPQ"),
    ("li", "Teks ini tampil di bawah judul besar pada hero website"),
    ("h2", "Seksi 02 — Bagian Kedua (Tentang Kami)"),
    ("p",  "Sama seperti Seksi 01. Gunakan foto yang lebih personal/hangat dan deskripsi yang lebih detail tentang visi atau pendekatan belajar TPQ."),
    ("h3", "Menyimpan:"),
    ("p",  "Tombol Simpan beranda muncul sebagai bar melayang di sudut kanan bawah. Tombol hanya aktif jika ada perubahan. Setelah disimpan, akan muncul notifikasi hijau dan perubahan langsung tampil di website publik."),
    ("spacer", ""),

    ("h1", "8. Kelola Informasi"),
    ("p",  "Menu: Informasi | URL: /admin/informasi"),
    ("h2", "8.1 Dokumentasi Kegiatan"),
    ("h3", "Menambah kegiatan:"),
    ("li", "Klik tombol Tambah kegiatan di kanan atas"),
    ("li", "Isi form yang muncul"),
    ("li", "Klik Simpan kegiatan"),
    ("h3", "Mengedit kegiatan:"),
    ("li", "Klik ikon pensil di baris kegiatan yang ingin diedit"),
    ("li", "Ubah data yang perlu diperbarui"),
    ("li", "Klik Simpan perubahan"),
    ("h3", "Menghapus kegiatan:"),
    ("li", "Klik ikon tempat sampah di baris yang ingin dihapus"),
    ("li", "Muncul dialog konfirmasi — klik Hapus untuk melanjutkan atau Batal untuk membatalkan"),
    ("note", "Penghapusan bersifat permanen dan tidak dapat dibatalkan."),
    ("h2", "8.2 Pengaturan Kontak & Pendaftaran"),
    ("table_header", ["Field", "Keterangan"]),
    ("table_row",    ["Link pendaftaran", "URL Google Form atau link pendaftaran lainnya"]),
    ("table_row",    ["Nomor WhatsApp", "Format: 08xx... Tombol WhatsApp akan menggunakan nomor ini"]),
    ("table_row",    ["Instagram", "Nama atau URL halaman Instagram TPQ"]),
    ("table_row",    ["Facebook", "Nama atau URL halaman Facebook TPQ"]),
    ("table_row",    ["Link Google Maps", "URL Google Maps ke lokasi TPQ"]),
    ("table_row",    ["Alamat", "Alamat lengkap TPQ yang tampil di footer dan halaman informasi"]),
    ("spacer", ""),

    ("h1", "9. Kelola Profil"),
    ("p",  "Menu: Profil | URL: /admin/profil"),
    ("h2", "9.1 Data Pengajar"),
    ("table_header", ["Field", "Wajib", "Keterangan"]),
    ("table_row",    ["Nama lengkap", "Ya", "Nama lengkap pengajar"]),
    ("table_row",    ["Jabatan", "Tidak", "Contoh: Ustadz, Ustadzah"]),
    ("table_row",    ["Tempat, tanggal lahir", "Tidak", "Contoh: Bojonegoro, 1 Januari 1990"]),
    ("table_row",    ["Alamat", "Tidak", "Alamat tempat tinggal pengajar"]),
    ("h2", "9.2 Data Kelas"),
    ("table_header", ["Field", "Wajib", "Keterangan"]),
    ("table_row",    ["Nama kelas", "Ya", "Contoh: Kelas 1, Kelas 2"]),
    ("table_row",    ["Keterangan", "Tidak", "Deskripsi singkat materi atau tingkatan"]),
    ("note", "Perhatian: Jika sebuah kelas dihapus, semua santri di kelas tersebut akan otomatis dilepas dari kelas (data santri tidak terhapus, hanya status kelasnya menjadi kosong)."),
    ("spacer", ""),

    ("h1", "10. Kelola Data Santri & Pengajar"),
    ("p",  "Menu: Data | URL: /admin/data"),
    ("p",  "Halaman ini menampilkan semua data pengajar dan santri secara lengkap dalam satu tempat, dilengkapi fitur pencarian live. Ketik nama di kolom pencarian untuk memfilter data. Klik tombol × untuk menghapus hasil pencarian."),
    ("h2", "Field Santri"),
    ("table_header", ["Field", "Wajib", "Keterangan"]),
    ("table_row",    ["Nama lengkap", "Ya", "Nama lengkap santri"]),
    ("table_row",    ["Tempat, tanggal lahir", "Tidak", "Contoh: Bojonegoro, 1 Januari 2015"]),
    ("table_row",    ["Alamat", "Tidak", "Alamat tempat tinggal santri"]),
    ("table_row",    ["Kelas", "Tidak", "Pilih dari daftar kelas. Tambah kelas dulu di menu Profil jika belum ada."]),
    ("spacer", ""),

    ("h1", "11. Kelola Akun Admin"),
    ("p",  "Menu: Akun | URL: /admin/akun"),
    ("h3", "Mengubah Username:"),
    ("li", "Isi field Username baru"),
    ("li", "Kosongkan field Password jika tidak ingin mengubah password"),
    ("li", "Klik Simpan akun"),
    ("h3", "Mengubah Password:"),
    ("li", "Isi field Password baru (minimal 6 karakter)"),
    ("li", "Klik ikon mata untuk melihat/menyembunyikan password"),
    ("li", "Klik Simpan akun"),
    ("note", "Penting: Setelah menyimpan, gunakan username dan password baru untuk login berikutnya. Catat di tempat yang aman karena password tidak bisa ditampilkan kembali dari sistem."),
    ("spacer", ""),

    ("h1", "12. Form Tambah & Edit Data"),
    ("p",  "Semua form untuk menambah atau mengedit data menggunakan tampilan yang sama."),
    ("h2", "Jenis Field"),
    ("table_header", ["Jenis", "Keterangan"]),
    ("table_row",    ["Text", "Kotak isian satu baris. Contoh: nama, jabatan, TTL."]),
    ("table_row",    ["Textarea", "Kotak isian banyak baris. Contoh: alamat, deskripsi kegiatan."]),
    ("table_row",    ["Kelas (dropdown)", "Pilihan kelas dari daftar yang tersedia."]),
    ("table_row",    ["Foto (image drop)", "Area unggah foto. Klik atau seret file JPG/PNG."]),
    ("h3", "Validasi:"),
    ("p",  "Field yang bertanda * (bintang merah) wajib diisi. Jika dikosongkan dan tombol Simpan diklik, akan muncul pesan kesalahan berwarna merah."),
    ("spacer", ""),

    ("h1", "13. Keluar dari Panel Admin"),
    ("h3", "Cara 1 — Tombol Logout:"),
    ("li", "Klik ikon logout di sudut kiri bawah sidebar"),
    ("li", "Anda akan keluar dan diarahkan ke halaman beranda"),
    ("h3", "Cara 2 — Tutup browser:"),
    ("p",  "Sesi admin akan otomatis berakhir saat tab atau browser ditutup. Membuka kembali website akan meminta login ulang."),
    ("spacer", ""),

    ("h1", "14. Catatan Penting"),
    ("h2", "Keamanan"),
    ("li", "Jangan bagikan username dan password kepada pihak yang tidak berwenang"),
    ("li", "Segera ganti password jika merasa akun diakses oleh pihak lain melalui menu Akun"),
    ("li", "Login ulang diperlukan setiap kali browser ditutup atau halaman di-refresh"),
    ("h2", "Penghapusan Data"),
    ("p",  "Penghapusan data bersifat permanen. Selalu baca dialog konfirmasi sebelum menekan tombol Hapus. Data yang sudah dihapus tidak dapat dipulihkan."),
    ("h2", "Foto & Gambar"),
    ("li", "Format yang didukung: JPG dan PNG"),
    ("li", "Foto dikompres otomatis saat diunggah"),
    ("li", "Untuk foto hero, gunakan foto horizontal/lanskap dengan pencahayaan yang baik"),
    ("li", "Untuk foto kegiatan, rasio 2:1 memberikan tampilan terbaik"),
    ("h2", "Nomor WhatsApp"),
    ("p",  "Isi nomor WhatsApp tanpa tanda hubung atau spasi. Contoh benar: 085123456789. Sistem akan otomatis memformatnya menjadi tautan WhatsApp."),
    ("h2", "Link Pendaftaran Google Form"),
    ("li", "Buka Google Form Anda"),
    ("li", "Klik tombol Kirim di Google Form"),
    ("li", "Salin link yang muncul"),
    ("li", "Tempelkan di field Link pendaftaran pada menu Informasi"),
]

OUT_DIR = Path(__file__).parent.parent / "docs"

# ═══════════════════════════════════════════════════════════════════
# BUILD DOCX
# ═══════════════════════════════════════════════════════════════════

def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document()

    # ── Page margin ──────────────────────────────────────────────
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin   = Cm(3.0)
        section.right_margin  = Cm(2.5)

    # ── Style helpers ────────────────────────────────────────────
    def set_font(run, name="Calibri", size=11, bold=False, color=None):
        run.font.name  = name
        run.font.size  = Pt(size)
        run.font.bold  = bold
        if color:
            run.font.color.rgb = RGBColor(*color)

    def add_heading(text, level):
        p = doc.add_heading(text, level=level)
        p.paragraph_format.space_before = Pt(16 if level == 1 else 10)
        p.paragraph_format.space_after  = Pt(4)
        for run in p.runs:
            run.font.name = "Calibri"
            if level == 1:
                run.font.size  = Pt(14)
                run.font.color.rgb = RGBColor(0x22, 0x35, 0x29)   # brand-800
            elif level == 2:
                run.font.size  = Pt(12)
                run.font.color.rgb = RGBColor(0x2c, 0x42, 0x33)   # brand-700
            else:
                run.font.size  = Pt(11)
                run.font.color.rgb = RGBColor(0x39, 0x53, 0x3f)   # brand-600

    def add_para(text, indent=0):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        if indent:
            p.paragraph_format.left_indent = Cm(indent)
        run = p.add_run(text)
        set_font(run)

    def add_bullet(text):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(text)
        set_font(run)

    def add_note(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent  = Cm(0.5)
        p.paragraph_format.right_indent = Cm(0.5)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after  = Pt(4)
        run = p.add_run("ℹ  " + text)
        set_font(run, size=10, color=(0x2c, 0x42, 0x33))
        # border via XML
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        for side in ("top","left","bottom","right"):
            bdr = OxmlElement(f"w:{side}")
            bdr.set(qn("w:val"),   "single")
            bdr.set(qn("w:sz"),    "4")
            bdr.set(qn("w:space"), "4")
            bdr.set(qn("w:color"), "2c4233")
            pBdr.append(bdr)
        pPr.append(pBdr)
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"),   "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"),  "eef2ee")
        pPr.append(shd)

    def shade_row(row, hex_color):
        for cell in row.cells:
            tc   = cell._tc
            tcPr = tc.get_or_add_tcPr()
            shd  = OxmlElement("w:shd")
            shd.set(qn("w:val"),   "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"),  hex_color)
            tcPr.append(shd)

    def add_table(header_cols, rows_data):
        num_cols = len(header_cols)
        tbl = doc.add_table(rows=1, cols=num_cols)
        tbl.style = "Table Grid"
        hdr = tbl.rows[0]
        shade_row(hdr, "223529")
        for i, col in enumerate(header_cols):
            cell = hdr.cells[i]
            cell.text = ""
            run = cell.paragraphs[0].add_run(col)
            set_font(run, size=10, bold=True, color=(0xff, 0xff, 0xff))
        for row_data in rows_data:
            row = tbl.add_row()
            shade_row(row, "f7f4ec")
            for i, val in enumerate(row_data):
                row.cells[i].text = ""
                run = row.cells[i].paragraphs[0].add_run(val)
                set_font(run, size=10)
        doc.add_paragraph()

    # ── Cover page ───────────────────────────────────────────────
    # Logo
    logo_path = OUT_DIR.parent / "public" / "logotpq.png"
    if logo_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(str(logo_path), width=Cm(4))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(TITLE)
    set_font(run, size=22, bold=True, color=(0x22, 0x35, 0x29))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(SUBTITLE)
    set_font(run, size=18, bold=True, color=(0x2c, 0x42, 0x33))

    doc.add_paragraph()

    for txt in [VERSION, LOCATION, "Teknologi: React + TypeScript + Supabase"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(txt)
        set_font(run, size=11, color=(0x59, 0x63, 0x5b))

    doc.add_page_break()

    # ── Content ──────────────────────────────────────────────────
    tbl_header_buf = None
    tbl_rows_buf   = []

    def flush_table():
        nonlocal tbl_header_buf, tbl_rows_buf
        if tbl_header_buf:
            add_table(tbl_header_buf, tbl_rows_buf)
        tbl_header_buf = None
        tbl_rows_buf   = []

    for kind, data in CONTENT:
        if kind == "table_header":
            flush_table()
            tbl_header_buf = data
            tbl_rows_buf   = []
        elif kind == "table_row":
            tbl_rows_buf.append(data)
        else:
            flush_table()
            if   kind == "h1":      add_heading(data, 1)
            elif kind == "h2":      add_heading(data, 2)
            elif kind == "h3":      add_heading(data, 3)
            elif kind == "p":       add_para(data)
            elif kind == "li":      add_bullet(data)
            elif kind == "note":    add_note(data)
            elif kind == "spacer":  doc.add_paragraph()

    flush_table()

    # Footer
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Dokumen ini disusun untuk keperluan pengelolaan website TPQ Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro.")
    set_font(run, size=9, color=(0x59, 0x63, 0x5b))

    out = OUT_DIR / "MANUAL_BOOK.docx"
    doc.save(str(out))
    print(f"✅  DOCX tersimpan: {out}")


# ═══════════════════════════════════════════════════════════════════
# BUILD PDF
# ═══════════════════════════════════════════════════════════════════

def build_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        HRFlowable, PageBreak, Image as RLImage,
    )
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas as rl_canvas

    # ── Warna brand ──────────────────────────────────────────────
    C_DARK   = colors.HexColor("#223529")
    C_MID    = colors.HexColor("#2c4233")
    C_LIGHT  = colors.HexColor("#eef2ee")
    C_CREAM  = colors.HexColor("#f7f4ec")
    C_SOFT   = colors.HexColor("#59635b")
    C_WHITE  = colors.white

    # ── Styles ───────────────────────────────────────────────────
    base = getSampleStyleSheet()

    def S(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)

    sH1 = S("H1", fontSize=14, leading=20, textColor=C_DARK,
             spaceBefore=18, spaceAfter=6, fontName="Helvetica-Bold")
    sH2 = S("H2", fontSize=12, leading=16, textColor=C_MID,
             spaceBefore=12, spaceAfter=4, fontName="Helvetica-Bold")
    sH3 = S("H3", fontSize=11, leading=14, textColor=C_MID,
             spaceBefore=8,  spaceAfter=3, fontName="Helvetica-Bold")
    sP  = S("P",  fontSize=10, leading=14, textColor=C_SOFT,
             spaceBefore=2,  spaceAfter=4)
    sLI = S("LI", fontSize=10, leading=14, textColor=C_SOFT,
             leftIndent=14,  spaceAfter=2,
             bulletIndent=4, bulletText="•")
    sNote = S("Note", fontSize=9, leading=13, textColor=C_MID,
              leftIndent=8, rightIndent=8, spaceBefore=4, spaceAfter=4,
              backColor=C_LIGHT, borderColor=C_MID, borderWidth=0.5,
              borderPadding=5)

    # ── Header & footer ─────────────────────────────────────────
    def on_page(canv, doc):
        canv.saveState()
        w, h = A4
        # Header strip
        canv.setFillColor(C_DARK)
        canv.rect(0, h - 1*cm, w, 1*cm, fill=1, stroke=0)
        canv.setFont("Helvetica-Bold", 8)
        canv.setFillColor(C_WHITE)
        canv.drawString(2*cm, h - 0.65*cm, "Manual Book — TPQ Hidayatul Mubtadiin")
        # Footer
        canv.setFont("Helvetica", 8)
        canv.setFillColor(C_SOFT)
        canv.drawString(2*cm, 0.7*cm, "Tlogohaji, Sumberrejo, Bojonegoro")
        canv.drawRightString(w - 2*cm, 0.7*cm, f"Halaman {doc.page}")
        canv.restoreState()

    # ── Document ────────────────────────────────────────────────
    out  = OUT_DIR / "MANUAL_BOOK.pdf"
    doc  = SimpleDocTemplate(
        str(out), pagesize=A4,
        leftMargin=3*cm, rightMargin=2.5*cm,
        topMargin=2.5*cm, bottomMargin=2*cm,
        title=f"{TITLE} {SUBTITLE}",
        author="TPQ Hidayatul Mubtadiin",
    )

    story = []

    # ── Cover ────────────────────────────────────────────────────
    logo_path = OUT_DIR.parent / "public" / "logotpq.png"
    if logo_path.exists():
        story.append(Spacer(1, 1*cm))
        img = RLImage(str(logo_path), width=4*cm, height=4*cm)
        img.hAlign = "CENTER"
        story.append(img)
        story.append(Spacer(1, 0.5*cm))

    story.append(Paragraph(TITLE,    S("CT1", fontSize=22, fontName="Helvetica-Bold",
                                        textColor=C_DARK, alignment=1, spaceAfter=4)))
    story.append(Paragraph(SUBTITLE, S("CT2", fontSize=18, fontName="Helvetica-Bold",
                                        textColor=C_MID,  alignment=1, spaceAfter=16)))
    story.append(HRFlowable(width="80%", color=C_MID, hAlign="CENTER"))
    story.append(Spacer(1, 0.4*cm))
    for txt in [VERSION, LOCATION, "Teknologi: React + TypeScript + Supabase"]:
        story.append(Paragraph(txt, S("CI", fontSize=11, textColor=C_SOFT,
                                       alignment=1, spaceAfter=3)))
    story.append(PageBreak())

    # ── Content ──────────────────────────────────────────────────
    tbl_header_buf = None
    tbl_rows_buf   = []

    def flush_table():
        nonlocal tbl_header_buf, tbl_rows_buf
        if not tbl_header_buf:
            return
        num_cols = len(tbl_header_buf)
        col_w = (doc.width) / num_cols

        table_data = [tbl_header_buf] + tbl_rows_buf
        t = Table(table_data, colWidths=[col_w]*num_cols, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND",  (0, 0), (-1, 0),  C_DARK),
            ("TEXTCOLOR",   (0, 0), (-1, 0),  C_WHITE),
            ("FONTNAME",    (0, 0), (-1, 0),  "Helvetica-Bold"),
            ("FONTSIZE",    (0, 0), (-1, 0),  9),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [C_CREAM, C_WHITE]),
            ("FONTNAME",    (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE",    (0, 1), (-1, -1), 9),
            ("TEXTCOLOR",   (0, 1), (-1, -1), C_SOFT),
            ("GRID",        (0, 0), (-1, -1), 0.3, colors.HexColor("#c1cfc3")),
            ("VALIGN",      (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",  (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING",(0,0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(t)
        story.append(Spacer(1, 0.3*cm))
        tbl_header_buf = None
        tbl_rows_buf.clear()

    for kind, data in CONTENT:
        if kind == "table_header":
            flush_table()
            tbl_header_buf = data
            tbl_rows_buf   = []
        elif kind == "table_row":
            tbl_rows_buf.append(data)
        else:
            flush_table()
            if   kind == "h1":    story.append(Paragraph(data, sH1))
            elif kind == "h2":    story.append(Paragraph(data, sH2))
            elif kind == "h3":    story.append(Paragraph(data, sH3))
            elif kind == "p":     story.append(Paragraph(data, sP))
            elif kind == "li":    story.append(Paragraph(data, sLI))
            elif kind == "note":  story.append(Paragraph("ℹ  " + data, sNote))
            elif kind == "spacer":story.append(Spacer(1, 0.3*cm))

    flush_table()

    story.append(Spacer(1, 1*cm))
    story.append(HRFlowable(width="100%", color=C_MID))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "Dokumen ini disusun untuk keperluan pengelolaan website TPQ Hidayatul Mubtadiin, "
        "Tlogohaji, Sumberrejo, Bojonegoro.",
        S("Footer", fontSize=8, textColor=C_SOFT, alignment=1)
    ))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"✅  PDF tersimpan: {out}")


# ─── Main ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Membangun DOCX...")
    build_docx()
    print("Membangun PDF...")
    build_pdf()
    print("Selesai.")
