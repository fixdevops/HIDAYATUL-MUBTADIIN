import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from build_manual_lib import Manual

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
ASSETS = ROOT / "docs" / "manual-assets"

m = Manual(ASSETS)
m.full_page_image("cover.png")
m.new_section(margins=True, roman=True, start=1, header=False, footer="front")
m.h1("Informasi Dokumen", page_break=False)
m.p("Tes paragraf isi manual. " * 30)
m.table(["Kolom A", "Kolom B"], [["Nilai 1", "Nilai 2"], ["Nilai 3", "Nilai 4"]], [4, 12], caption="Contoh tabel pengujian.")
m.h1("Daftar Isi")
m.toc(' TOC \\o "1-2" \\h \\z \\u ', "Daftar isi akan diperbarui.", note="Jika daftar belum tampil, klik kanan lalu pilih Perbarui Field.")
m.h1("Daftar Gambar")
m.toc(' TOC \\h \\z \\c "Gambar" ', "Daftar gambar akan diperbarui.")
m.new_section(margins=True, roman=False, start=1, header=False, footer="main")
m.set_main_header(m.doc.sections[-1])
m.h1("Pendahuluan", kicker="BAB 1", page_break=False)
m.p("Paragraf pembuka bab. " * 40)
m.figure("01-beranda-annot.jpg", "Halaman beranda dengan penanda bagian utama.")
m.bullets(["Butir pertama", "Butir kedua"])
m.ordered(["Langkah pertama", "Langkah kedua"])
m.callout("tip", "Tips", "Contoh tips untuk pengguna.")
m.new_section(margins=False, header=False)
m.full_page_image("back.png")
m.save(ROOT / "docs" / "_test_manual.docx")
print("saved")
