"""Membangun Manual Book Website TPQ Hidayatul Mubtadiin secara lengkap."""

import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from build_manual_lib import Manual
from content_front import build_front
from content_part1 import build_part1
from content_part2 import build_part2
from content_part3 import build_part3
from content_back import build_back

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
ASSETS = ROOT / "docs" / "manual-assets"
OUTPUT = ROOT / "docs" / "Manual_Book_Website_TPQ_Hidayatul_Mubtadiin.docx"


def main():
    m = Manual(ASSETS)

    # Sampul penuh
    m.full_page_image("cover.png")

    # Bagian depan: informasi dokumen, revisi, kata pengantar, daftar isi/gambar/tabel
    build_front(m)

    # Bagian utama: A4 dengan header/footer dan nomor halaman arab
    m.new_section(margins=True, roman=False, start=1, header=False, footer="main")
    m.set_main_header(m.doc.sections[-1])
    build_part1(m)
    build_part2(m)
    build_part3(m)
    build_back(m)

    # Sampul belakang penuh
    m.new_section(margins=False, header=False)
    m.full_page_image("back.png")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    m.save(OUTPUT)
    print(f"OUTPUT={OUTPUT}")
    print(f"FIGURES={m.doc.inline_shapes.__len__()}")
    print(f"TABLES={len(m.doc.tables)}")


if __name__ == "__main__":
    main()
