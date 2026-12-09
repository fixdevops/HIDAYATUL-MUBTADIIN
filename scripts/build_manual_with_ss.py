"""
Build manual book TPQ Hidayatul Mubtadiin — WITH screenshots
Menghasilkan: docs/MANUAL_BOOK.pdf dan docs/MANUAL_BOOK.docx
"""

from pathlib import Path

ROOT    = Path(__file__).parent.parent
OUT_DIR = ROOT / "docs"
SS_DIR  = OUT_DIR / "screenshots"
LOGO    = ROOT / "public" / "logotpq.png"

TITLE    = "Manual Book Website"
SUBTITLE = "TPQ Hidayatul Mubtadiin"
VERSION  = "Versi 1.0"
LOCATION = "Tlogohaji, Sumberrejo, Bojonegoro"

def ss(name):
    p = SS_DIR / f"{name}.png"
    return str(p) if p.exists() else None


# ═══════════════════════════════════════════════════════════════════
#  PDF
# ═══════════════════════════════════════════════════════════════════

def build_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        HRFlowable, PageBreak, Image as RLImage, KeepTogether,
    )
    from reportlab.platypus.flowables import HRFlowable

    W, H = A4

    C_DARK  = colors.HexColor("#223529")
    C_MID   = colors.HexColor("#2c4233")
    C_LIGHT = colors.HexColor("#eef2ee")
    C_CREAM = colors.HexColor("#f7f4ec")
    C_SOFT  = colors.HexColor("#59635b")
    C_WHITE = colors.white
    C_GOLD  = colors.HexColor("#dcc690")

    base = getSampleStyleSheet()

    def S(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)

    sH1   = S("H1",   fontSize=14, leading=20, textColor=C_DARK,  spaceBefore=20, spaceAfter=6,  fontName="Helvetica-Bold")
    sH2   = S("H2",   fontSize=12, leading=16, textColor=C_MID,   spaceBefore=14, spaceAfter=4,  fontName="Helvetica-Bold")
    sH3   = S("H3",   fontSize=11, leading=14, textColor=C_MID,   spaceBefore=10, spaceAfter=3,  fontName="Helvetica-Bold")
    sP    = S("P",    fontSize=10, leading=14, textColor=C_SOFT,  spaceBefore=2,  spaceAfter=4)
    sLI   = S("LI",   fontSize=10, leading=14, textColor=C_SOFT,  leftIndent=14,  spaceAfter=2,  bulletIndent=4, bulletText="•")
    sNote = S("Note", fontSize=9,  leading=13, textColor=C_MID,   leftIndent=8, rightIndent=8, spaceBefore=6, spaceAfter=6,
               backColor=C_LIGHT, borderColor=C_MID, borderWidth=0.5, borderPadding=6)
    sCaption = S("Cap", fontSize=8, leading=11, textColor=C_SOFT, alignment=1, spaceAfter=8, fontName="Helvetica-Oblique")

    def on_page(canv, doc):
        canv.saveState()
        # Header bar
        canv.setFillColor(C_DARK)
        canv.rect(0, H - 1*cm, W, 1*cm, fill=1, stroke=0)
        canv.setFont("Helvetica-Bold", 8)
        canv.setFillColor(C_WHITE)
        canv.drawString(2*cm, H - 0.65*cm, "Manual Book — TPQ Hidayatul Mubtadiin")
        # Footer
        canv.setFont("Helvetica", 8)
        canv.setFillColor(C_SOFT)
        canv.drawString(2*cm, 0.65*cm, "Tlogohaji, Sumberrejo, Bojonegoro")
        canv.drawRightString(W - 2*cm, 0.65*cm, f"Halaman {doc.page}")
        canv.restoreState()

    out = OUT_DIR / "MANUAL_BOOK.pdf"
    doc = SimpleDocTemplate(
        str(out), pagesize=A4,
        leftMargin=3*cm, rightMargin=2.5*cm,
        topMargin=2.5*cm, bottomMargin=2*cm,
        title=f"{TITLE} {SUBTITLE}",
        author="TPQ Hidayatul Mubtadiin",
    )

    PW = doc.width   # halaman width yang bisa dipakai

    def img_block(name, caption, width_ratio=0.95):
        path = ss(name)
        if not path:
            return []
        w = PW * width_ratio
        try:
            from PIL import Image as PILImage
            with PILImage.open(path) as im:
                iw, ih = im.size
            h = w * ih / iw
        except Exception:
            h = w * 0.6
        # Batasi tinggi agar tidak melebihi satu halaman
        max_h = H - 7*cm
        if h > max_h:
            h = max_h
            w = h * iw / ih
        img = RLImage(path, width=w, height=h)
        img.hAlign = "CENTER"
        return [img, Paragraph(caption, sCaption)]

    story = []

    # ── Cover ────────────────────────────────────────────────────
    if LOGO.exists():
        story.append(Spacer(1, 1.5*cm))
        logo = RLImage(str(LOGO), width=5*cm, height=5*cm)
        logo.hAlign = "CENTER"
        story.append(logo)
        story.append(Spacer(1, 0.6*cm))

    story.append(Paragraph(TITLE,    S("CT1", fontSize=22, fontName="Helvetica-Bold", textColor=C_DARK,  alignment=1, spaceAfter=4)))
    story.append(Paragraph(SUBTITLE, S("CT2", fontSize=18, fontName="Helvetica-Bold", textColor=C_MID,   alignment=1, spaceAfter=16)))
    story.append(HRFlowable(width="80%", color=C_MID, hAlign="CENTER"))
    story.append(Spacer(1, 0.4*cm))
    for txt in [VERSION, LOCATION, "Teknologi: React + TypeScript + Supabase"]:
        story.append(Paragraph(txt, S("CI", fontSize=11, textColor=C_SOFT, alignment=1, spaceAfter=3)))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════
    # BAB 1
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("1. Pendahuluan", sH1),
        Paragraph("Website TPQ Hidayatul Mubtadiin adalah website resmi Taman Pendidikan Al-Qur'an Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro. Website ini dibangun untuk dua keperluan:", sP),
        Paragraph("Untuk masyarakat umum:", sH3),
        Paragraph("Menampilkan profil dan informasi TPQ", sLI),
        Paragraph("Memperlihatkan dokumentasi kegiatan", sLI),
        Paragraph("Menyediakan akses pendaftaran santri baru", sLI),
        Paragraph("Menampilkan kontak dan lokasi TPQ", sLI),
        Paragraph("Untuk pengelola TPQ (admin):", sH3),
        Paragraph("Mengelola seluruh konten website tanpa perlu keahlian pemrograman", sLI),
        Paragraph("Menyimpan dan mengelola data pengajar, santri, dan kelas", sLI),
        Paragraph("Memperbarui informasi pendaftaran dan kontak", sLI),
        Paragraph("Menambah dokumentasi kegiatan", sLI),
        Paragraph("ℹ  Semua perubahan yang dilakukan admin langsung tampil di website tanpa perlu proses tambahan.", sNote),
        Spacer(1, 0.3*cm),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 2
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("2. Struktur Website", sH1),
        Paragraph("Website terdiri dari dua area utama:", sP),
    ]
    tbl_data = [
        ["Area", "Alamat URL", "Siapa yang Mengakses"],
        ["Beranda publik", "[url]/", "Semua pengunjung"],
        ["Halaman Informasi", "[url]/informasi", "Semua pengunjung"],
        ["Halaman Profil", "[url]/profil", "Semua pengunjung"],
        ["Login admin", "[url]/login", "Pengelola TPQ"],
        ["Panel admin", "[url]/admin", "Pengelola TPQ (harus login)"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story.append(Spacer(1, 0.3*cm))

    # ═══════════════════════════════════════════════════════════
    # BAB 3 — HALAMAN PUBLIK
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("3. Halaman Publik", sH1),
        Paragraph("Halaman publik dapat diakses oleh siapa saja tanpa perlu login. Di setiap halaman terdapat navigasi atas (Header), bagian bawah (Footer), dan tombol WhatsApp mengambang di sudut kanan bawah.", sP),

        Paragraph("3.1 Beranda", sH2),
        Paragraph("Halaman utama yang pertama dilihat pengunjung.", sP),
    ] + img_block("01-beranda", "Gambar 1 — Tampilan hero halaman Beranda")
    story += [
        Paragraph("Hero (Sambutan Utama)", sH3),
        Paragraph("Bagian paling atas dengan foto latar, teks sambutan, tombol Daftar sekarang, tombol Kenali pengajar kami, dan statistik jumlah santri, kelas, pengajar.", sP),
        Paragraph("Program & Kelas", sH3),
        Paragraph("Daftar kelas yang tersedia beserta jumlah santri di masing-masing kelas. Data diambil langsung dari database.", sP),
    ] + img_block("03-beranda-kelas", "Gambar 2 — Bagian Program & Kelas di halaman Beranda")
    story += [
        Paragraph("Momen Terbaru & Footer", sH3),
    ] + img_block("04-beranda-footer", "Gambar 3 — Footer dan momen terbaru")
    story.append(Spacer(1, 0.3*cm))

    story += [
        Paragraph("3.2 Halaman Informasi", sH2),
        Paragraph("Menampilkan galeri dokumentasi kegiatan dan informasi pendaftaran.", sP),
    ] + img_block("05-informasi", "Gambar 4 — Galeri dokumentasi kegiatan")
    story += img_block("06-informasi-daftar", "Gambar 5 — Bagian pendaftaran dan kontak")
    story += [
        Paragraph("ℹ  Bagian pendaftaran dapat diakses langsung via URL yang berakhiran #pendaftaran.", sNote),
        Spacer(1, 0.3*cm),

        Paragraph("3.3 Halaman Profil", sH2),
        Paragraph("Menampilkan tim pengajar dan daftar kelas beserta jumlah santri.", sP),
    ] + img_block("07-profil", "Gambar 6 — Tim Pengajar di halaman Profil")
    story += img_block("08-profil-kelas", "Gambar 7 — Daftar kelas dan sebaran santri")
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════
    # BAB 4 — LOGIN
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("4. Masuk ke Panel Admin", sH1),
        Paragraph("Panel admin hanya dapat diakses oleh pengelola TPQ yang memiliki akun.", sP),
    ] + img_block("09-login", "Gambar 8 — Halaman login")
    story += [
        Paragraph("Langkah masuk:", sH3),
        Paragraph("Buka browser dan kunjungi [url-website]/login", sLI),
        Paragraph("Masukkan Username dan Password", sLI),
        Paragraph("Klik tombol Masuk ke dashboard", sLI),
        Paragraph("Jika berhasil, Anda diarahkan ke halaman Ringkasan admin", sLI),
    ] + img_block("10-login-terisi", "Gambar 9 — Form login dengan data yang sudah diisi")
    story += [
        Paragraph("ℹ  Penting: Setiap kali menutup browser atau me-refresh halaman, Anda akan diminta login kembali. Ini adalah fitur keamanan yang disengaja.", sNote),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 5 — NAVIGASI
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("5. Panel Admin — Navigasi", sH1),
        Paragraph("Setelah berhasil masuk, Anda akan melihat panel admin dengan sidebar navigasi di sebelah kiri.", sP),
        Paragraph("Grup Konten:", sH3),
    ]
    tbl_data = [
        ["Menu", "Fungsi"],
        ["Ringkasan", "Tampilan ikhtisar semua data dan pintasan cepat"],
        ["Beranda",   "Edit foto dan deskripsi halaman depan website"],
        ["Informasi", "Kelola kegiatan dan pengaturan kontak/pendaftaran"],
        ["Profil",    "Kelola data pengajar dan kelas"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story += [Paragraph("Grup Sistem:", sH3)]
    tbl_data = [
        ["Menu", "Fungsi"],
        ["Data",  "Lihat dan kelola semua data pengajar dan santri"],
        ["Akun",  "Ubah username dan password admin"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story.append(Spacer(1, 0.3*cm))

    # ═══════════════════════════════════════════════════════════
    # BAB 6 — DASHBOARD
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("6. Ringkasan (Dashboard)", sH1),
        Paragraph("Halaman pertama setelah login. Berisi gambaran umum kondisi TPQ.", sP),
    ] + img_block("11-admin-ringkasan", "Gambar 10 — Dashboard admin bagian atas")
    story += img_block("12-admin-ringkasan-bawah", "Gambar 11 — Dashboard admin bagian bawah (kegiatan & pengajar)")
    story += [
        Paragraph("Sapaan personalisasi — nama admin, tanggal, ringkasan data", sLI),
        Paragraph("Statistik 4 kartu — jumlah Pengajar, Santri, Kelas, dan Kegiatan", sLI),
        Paragraph("Sebaran santri per kelas — diagram batang horizontal", sLI),
        Paragraph("Aksi cepat — pintasan ke Tambah pengajar, Santri, Kegiatan, Perbarui akun", sLI),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 7 — BERANDA
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("7. Kelola Beranda", sH1),
        Paragraph("Menu: Beranda | URL: /admin/beranda", sP),
        Paragraph("Digunakan untuk mengedit dua seksi utama pada halaman depan website.", sP),
    ] + img_block("13-admin-beranda", "Gambar 12 — Halaman kelola Beranda admin")
    story += [
        Paragraph("Seksi 01 — Bagian Utama (Hero):", sH3),
        Paragraph("Klik area foto atau seret file gambar ke dalamnya", sLI),
        Paragraph("Pilih file JPG atau PNG dari komputer Anda", sLI),
        Paragraph("Tulis 2–4 kalimat singkat sebagai deskripsi sambutan", sLI),
        Paragraph("Seksi 02 — Bagian Kedua (Tentang Kami):", sH3),
        Paragraph("Sama seperti Seksi 01, gunakan foto yang lebih personal/hangat", sLI),
        Paragraph("Tulis deskripsi yang lebih detail tentang visi atau pendekatan belajar TPQ", sLI),
        Paragraph("ℹ  Tombol Simpan beranda muncul melayang di sudut kanan bawah dan hanya aktif jika ada perubahan. Setelah disimpan, perubahan langsung tampil di website publik.", sNote),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 8 — INFORMASI
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("8. Kelola Informasi", sH1),
        Paragraph("Menu: Informasi | URL: /admin/informasi", sP),

        Paragraph("8.1 Dokumentasi Kegiatan", sH2),
    ] + img_block("14-admin-informasi", "Gambar 13 — Tabel dokumentasi kegiatan")
    story += [
        Paragraph("Menambah kegiatan:", sH3),
        Paragraph("Klik tombol Tambah kegiatan di kanan atas", sLI),
        Paragraph("Isi form (judul wajib, deskripsi dan foto opsional)", sLI),
        Paragraph("Klik Simpan kegiatan", sLI),
        Paragraph("Mengedit / Menghapus:", sH3),
        Paragraph("Klik ikon pensil (✏) untuk mengedit baris yang diinginkan", sLI),
        Paragraph("Klik ikon tempat sampah (🗑) lalu konfirmasi untuk menghapus", sLI),
        Paragraph("ℹ  Penghapusan bersifat permanen dan tidak dapat dibatalkan.", sNote),

        Paragraph("8.2 Pengaturan Kontak & Pendaftaran", sH2),
    ] + img_block("15-admin-informasi-pengaturan", "Gambar 14 — Form pengaturan kontak dan pendaftaran")
    tbl_data = [
        ["Field", "Keterangan"],
        ["Link pendaftaran",  "URL Google Form atau link pendaftaran lainnya"],
        ["Nomor WhatsApp",    "Format: 08xx... Tombol WhatsApp akan menggunakan nomor ini"],
        ["Instagram",         "Nama atau URL halaman Instagram TPQ"],
        ["Facebook",          "Nama atau URL halaman Facebook TPQ"],
        ["Link Google Maps",  "URL Google Maps ke lokasi TPQ"],
        ["Alamat",            "Alamat lengkap TPQ yang tampil di footer dan halaman informasi"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════
    # BAB 9 — PROFIL
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("9. Kelola Profil", sH1),
        Paragraph("Menu: Profil | URL: /admin/profil", sP),

        Paragraph("9.1 Data Pengajar", sH2),
    ] + img_block("16-admin-profil", "Gambar 15 — Tabel data pengajar")
    tbl_data = [
        ["Field", "Wajib", "Keterangan"],
        ["Nama lengkap",           "Ya",   "Nama lengkap pengajar"],
        ["Jabatan",                "Tidak", "Contoh: Ustadz, Ustadzah"],
        ["Tempat, tanggal lahir",  "Tidak", "Contoh: Bojonegoro, 1 Januari 1990"],
        ["Alamat",                 "Tidak", "Alamat tempat tinggal pengajar"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))

    story += [
        Paragraph("9.2 Data Kelas", sH2),
    ] + img_block("17-admin-profil-kelas", "Gambar 16 — Tabel data kelas")
    tbl_data = [
        ["Field", "Wajib", "Keterangan"],
        ["Nama kelas",  "Ya",   "Contoh: Kelas 1, Kelas 2"],
        ["Keterangan",  "Tidak", "Deskripsi singkat materi atau tingkatan"],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story += [
        Paragraph("ℹ  Perhatian: Jika sebuah kelas dihapus, semua santri di kelas tersebut akan otomatis dilepas dari kelas (data santri tidak terhapus, hanya status kelasnya menjadi kosong).", sNote),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 10 — DATA
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("10. Kelola Data Santri & Pengajar", sH1),
        Paragraph("Menu: Data | URL: /admin/data", sP),
        Paragraph("Menampilkan semua data pengajar dan santri dalam satu tempat, dilengkapi fitur pencarian live.", sP),
    ] + img_block("18-admin-data", "Gambar 17 — Halaman Data dengan kotak pencarian dan tabel pengajar")
    story += img_block("19-admin-data-santri", "Gambar 18 — Tabel data santri lengkap dengan kolom kelas")
    tbl_data = [
        ["Field", "Wajib", "Keterangan"],
        ["Nama lengkap",           "Ya",   "Nama lengkap santri"],
        ["Tempat, tanggal lahir",  "Tidak", "Contoh: Bojonegoro, 1 Januari 2015"],
        ["Alamat",                 "Tidak", "Alamat tempat tinggal santri"],
        ["Kelas",                  "Tidak", "Pilih dari daftar kelas. Tambah kelas dulu di menu Profil jika belum ada."],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════
    # BAB 11 — AKUN
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("11. Kelola Akun Admin", sH1),
        Paragraph("Menu: Akun | URL: /admin/akun", sP),
    ] + img_block("20-admin-akun", "Gambar 19 — Halaman kelola akun admin")
    story += [
        Paragraph("Mengubah Username:", sH3),
        Paragraph("Isi field Username baru, kosongkan Password jika tidak ingin diubah", sLI),
        Paragraph("Klik Simpan akun", sLI),
        Paragraph("Mengubah Password:", sH3),
        Paragraph("Isi field Password baru (minimal 6 karakter)", sLI),
        Paragraph("Klik ikon mata untuk melihat/menyembunyikan password", sLI),
        Paragraph("Klik Simpan akun", sLI),
        Paragraph("ℹ  Penting: Setelah menyimpan, gunakan username dan password baru untuk login berikutnya. Catat di tempat yang aman karena password tidak dapat ditampilkan kembali.", sNote),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 12 — FORM
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("12. Form Tambah & Edit Data", sH1),
        Paragraph("Semua form untuk menambah atau mengedit data menggunakan tampilan yang sama.", sP),

        Paragraph("Form Tambah Pengajar", sH2),
    ] + img_block("21-form-tambah-pengajar", "Gambar 20 — Form tambah data pengajar")
    story += [
        Paragraph("Form Tambah Santri", sH2),
    ] + img_block("22-form-tambah-santri", "Gambar 21 — Form tambah data santri dengan pilihan kelas")
    story += [
        Paragraph("Form Tambah Kegiatan", sH2),
    ] + img_block("23-form-tambah-kegiatan", "Gambar 22 — Form tambah kegiatan dengan unggah foto")
    tbl_data = [
        ["Jenis Field", "Keterangan"],
        ["Text",        "Kotak isian satu baris. Contoh: nama, jabatan, TTL."],
        ["Textarea",    "Kotak isian banyak baris. Contoh: alamat, deskripsi kegiatan."],
        ["Kelas (dropdown)", "Pilihan kelas dari daftar yang tersedia."],
        ["Foto (image drop)", "Area unggah foto. Klik atau seret file JPG/PNG."],
    ]
    story.append(_make_table(tbl_data, PW, C_DARK, C_WHITE, C_CREAM, C_SOFT))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════
    # BAB 13 — LOGOUT
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("13. Keluar dari Panel Admin", sH1),
        Paragraph("Cara 1 — Tombol Logout:", sH3),
        Paragraph("Klik ikon logout di sudut kiri bawah sidebar", sLI),
        Paragraph("Anda akan keluar dan diarahkan ke halaman beranda", sLI),
        Paragraph("Cara 2 — Tutup browser:", sH3),
        Paragraph("Sesi admin otomatis berakhir saat tab atau browser ditutup.", sP),
        Spacer(1, 0.3*cm),
    ]

    # ═══════════════════════════════════════════════════════════
    # BAB 14 — MOBILE
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("14. Tampilan Mobile", sH1),
        Paragraph("Website mendukung tampilan mobile. Semua fitur dapat diakses dari perangkat smartphone.", sP),
    ] + img_block("24-mobile-beranda", "Gambar 23 — Tampilan mobile halaman Beranda", width_ratio=0.45)
    story += img_block("25-mobile-login",  "Gambar 24 — Tampilan mobile halaman Login",   width_ratio=0.45)
    story += img_block("26-mobile-admin",  "Gambar 25 — Tampilan mobile Dashboard admin", width_ratio=0.45)
    story += img_block("27-mobile-sidebar","Gambar 26 — Sidebar navigasi admin di mobile", width_ratio=0.45)
    story.append(Spacer(1, 0.3*cm))

    # ═══════════════════════════════════════════════════════════
    # BAB 15 — CATATAN
    # ═══════════════════════════════════════════════════════════
    story += [
        Paragraph("15. Catatan Penting", sH1),
        Paragraph("Keamanan", sH2),
        Paragraph("Jangan bagikan username dan password kepada pihak yang tidak berwenang", sLI),
        Paragraph("Segera ganti password jika merasa akun diakses pihak lain (menu Akun)", sLI),
        Paragraph("Login ulang diperlukan setiap kali browser ditutup atau halaman di-refresh", sLI),
        Paragraph("Penghapusan Data", sH2),
        Paragraph("Penghapusan bersifat permanen. Selalu baca dialog konfirmasi sebelum menekan tombol Hapus. Data yang sudah dihapus tidak dapat dipulihkan.", sP),
        Paragraph("Foto & Gambar", sH2),
        Paragraph("Format yang didukung: JPG dan PNG", sLI),
        Paragraph("Foto dikompres otomatis saat diunggah", sLI),
        Paragraph("Untuk foto hero, gunakan foto horizontal/lanskap dengan pencahayaan yang baik", sLI),
        Paragraph("Nomor WhatsApp", sH2),
        Paragraph("Isi tanpa tanda hubung atau spasi. Contoh benar: 085123456789. Sistem akan otomatis memformatnya menjadi tautan WhatsApp.", sP),
        Paragraph("Link Pendaftaran Google Form", sH2),
        Paragraph("Buka Google Form → klik Kirim → salin link → tempelkan di field Link pendaftaran pada menu Informasi.", sP),
        Spacer(1, 1*cm),
        HRFlowable(width="100%", color=C_MID),
        Spacer(1, 0.3*cm),
        Paragraph("Dokumen ini disusun untuk keperluan pengelolaan website TPQ Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro.", S("FT", fontSize=8, textColor=C_SOFT, alignment=1)),
    ]

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"✅  PDF tersimpan: {out}")


def _make_table(data, pw, c_dark, c_white, c_cream, c_soft):
    from reportlab.platypus import Table, TableStyle
    from reportlab.lib import colors
    num_cols = len(data[0])
    col_w    = pw / num_cols
    t = Table(data, colWidths=[col_w]*num_cols, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",     (0,0),  (-1,0),  c_dark),
        ("TEXTCOLOR",      (0,0),  (-1,0),  c_white),
        ("FONTNAME",       (0,0),  (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0),  (-1,0),  9),
        ("ROWBACKGROUNDS", (0,1),  (-1,-1), [c_cream, colors.white]),
        ("FONTNAME",       (0,1),  (-1,-1), "Helvetica"),
        ("FONTSIZE",       (0,1),  (-1,-1), 9),
        ("TEXTCOLOR",      (0,1),  (-1,-1), c_soft),
        ("GRID",           (0,0),  (-1,-1), 0.3, colors.HexColor("#c1cfc3")),
        ("VALIGN",         (0,0),  (-1,-1), "MIDDLE"),
        ("TOPPADDING",     (0,0),  (-1,-1), 5),
        ("BOTTOMPADDING",  (0,0),  (-1,-1), 5),
        ("LEFTPADDING",    (0,0),  (-1,-1), 6),
    ]))
    from reportlab.platypus import Spacer
    from reportlab.lib.units import cm
    return t


# ═══════════════════════════════════════════════════════════════════
# DOCX
# ═══════════════════════════════════════════════════════════════════

def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from PIL import Image as PILImage

    doc = Document()
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin   = Cm(3.0)
        section.right_margin  = Cm(2.5)

    PAGE_W = 21.0 - 3.0 - 2.5  # cm

    def font(run, size=11, bold=False, color=None, name="Calibri"):
        run.font.name = name
        run.font.size = Pt(size)
        run.font.bold = bold
        if color:
            run.font.color.rgb = RGBColor(*color)

    def heading(text, level, before=16):
        p = doc.add_heading(text, level=level)
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after  = Pt(4)
        clr = {1:(0x22,0x35,0x29), 2:(0x2c,0x42,0x33), 3:(0x39,0x53,0x3f)}.get(level,(0,0,0))
        sz  = {1:14, 2:12, 3:11}.get(level, 11)
        for r in p.runs:
            font(r, size=sz, bold=True, color=clr)

    def para(text, indent=0):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        if indent: p.paragraph_format.left_indent = Cm(indent)
        font(p.add_run(text))

    def bullet(text):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        font(p.add_run(text))

    def note(text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent  = Cm(0.5)
        p.paragraph_format.right_indent = Cm(0.5)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after  = Pt(4)
        r = p.add_run("ℹ  " + text)
        font(r, size=10, color=(0x2c,0x42,0x33))
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        for side in ("top","left","bottom","right"):
            b = OxmlElement(f"w:{side}")
            b.set(qn("w:val"),"single"); b.set(qn("w:sz"),"4")
            b.set(qn("w:space"),"4");   b.set(qn("w:color"),"2c4233")
            pBdr.append(b)
        pPr.append(pBdr)
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"),"clear"); shd.set(qn("w:color"),"auto"); shd.set(qn("w:fill"),"eef2ee")
        pPr.append(shd)

    def table(header_cols, rows):
        n = len(header_cols)
        tbl = doc.add_table(rows=1, cols=n)
        tbl.style = "Table Grid"
        hrow = tbl.rows[0]
        shade(hrow, "223529")
        for i,c in enumerate(header_cols):
            hrow.cells[i].text = ""
            font(hrow.cells[i].paragraphs[0].add_run(c), size=10, bold=True, color=(255,255,255))
        for rd in rows:
            r = tbl.add_row()
            shade(r, "f7f4ec")
            for i,v in enumerate(rd):
                r.cells[i].text = ""
                font(r.cells[i].paragraphs[0].add_run(v), size=10)
        doc.add_paragraph()

    def shade(row, hex_c):
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            shd  = OxmlElement("w:shd")
            shd.set(qn("w:val"),"clear"); shd.set(qn("w:color"),"auto"); shd.set(qn("w:fill"),hex_c)
            tcPr.append(shd)

    def insert_image(name, caption, width_cm=14):
        path = ss(name)
        if not path:
            return
        try:
            with PILImage.open(path) as im:
                iw, ih = im.size
            h_cm = width_cm * ih / iw
            if h_cm > 22:
                h_cm = 22
                width_cm = h_cm * iw / ih
        except Exception:
            h_cm = width_cm * 0.6
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(path, width=Cm(width_cm))
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cp.add_run(caption)
        font(r, size=9, color=(0x59,0x63,0x5b))
        cp.paragraph_format.space_after = Pt(8)

    # ── Cover ────────────────────────────────────────────────────
    if LOGO.exists():
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(LOGO), width=Cm(4))

    for txt, sz, bold, clr in [
        (TITLE,    22, True,  (0x22,0x35,0x29)),
        (SUBTITLE, 18, True,  (0x2c,0x42,0x33)),
        (VERSION,  11, False, (0x59,0x63,0x5b)),
        (LOCATION, 11, False, (0x59,0x63,0x5b)),
        ("Teknologi: React + TypeScript + Supabase", 10, False, (0x59,0x63,0x5b)),
    ]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        font(p.add_run(txt), size=sz, bold=bold, color=clr)

    doc.add_page_break()

    # ── Bab 1 ────────────────────────────────────────────────────
    heading("1. Pendahuluan", 1)
    para("Website TPQ Hidayatul Mubtadiin adalah website resmi Taman Pendidikan Al-Qur'an Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro.")
    heading("Untuk masyarakat umum:", 3, before=8)
    for t in ["Menampilkan profil dan informasi TPQ","Memperlihatkan dokumentasi kegiatan",
              "Menyediakan akses pendaftaran santri baru","Menampilkan kontak dan lokasi TPQ"]: bullet(t)
    heading("Untuk pengelola TPQ (admin):", 3, before=8)
    for t in ["Mengelola seluruh konten website tanpa perlu keahlian pemrograman",
              "Menyimpan dan mengelola data pengajar, santri, dan kelas",
              "Memperbarui informasi pendaftaran dan kontak","Menambah dokumentasi kegiatan"]: bullet(t)
    note("Semua perubahan yang dilakukan admin langsung tampil di website tanpa perlu proses tambahan.")

    # ── Bab 2 ────────────────────────────────────────────────────
    heading("2. Struktur Website", 1)
    table(["Area","Alamat URL","Siapa yang Mengakses"],[
        ["Beranda publik","[url]/","Semua pengunjung"],
        ["Halaman Informasi","[url]/informasi","Semua pengunjung"],
        ["Halaman Profil","[url]/profil","Semua pengunjung"],
        ["Login admin","[url]/login","Pengelola TPQ"],
        ["Panel admin","[url]/admin","Pengelola TPQ (harus login)"],
    ])

    # ── Bab 3 ────────────────────────────────────────────────────
    heading("3. Halaman Publik", 1)
    heading("3.1 Beranda", 2)
    para("Halaman utama yang pertama dilihat pengunjung.")
    insert_image("01-beranda", "Gambar 1 — Tampilan hero halaman Beranda")
    insert_image("03-beranda-kelas", "Gambar 2 — Bagian Program & Kelas")
    insert_image("04-beranda-footer", "Gambar 3 — Footer dan momen terbaru")
    heading("3.2 Halaman Informasi", 2)
    para("Menampilkan galeri dokumentasi kegiatan dan informasi pendaftaran.")
    insert_image("05-informasi", "Gambar 4 — Galeri dokumentasi kegiatan")
    insert_image("06-informasi-daftar", "Gambar 5 — Bagian pendaftaran dan kontak")
    heading("3.3 Halaman Profil", 2)
    insert_image("07-profil", "Gambar 6 — Tim Pengajar di halaman Profil")
    insert_image("08-profil-kelas", "Gambar 7 — Daftar kelas dan sebaran santri")

    # ── Bab 4 ────────────────────────────────────────────────────
    heading("4. Masuk ke Panel Admin", 1)
    insert_image("09-login", "Gambar 8 — Halaman login")
    heading("Langkah masuk:", 3, before=8)
    for t in ["Buka browser dan kunjungi [url-website]/login",
              "Masukkan Username dan Password","Klik tombol Masuk ke dashboard",
              "Jika berhasil, Anda diarahkan ke halaman Ringkasan admin"]: bullet(t)
    insert_image("10-login-terisi", "Gambar 9 — Form login dengan data yang sudah diisi")
    note("Penting: Setiap kali menutup browser atau me-refresh halaman, Anda akan diminta login kembali. Ini adalah fitur keamanan yang disengaja.")

    # ── Bab 5 ────────────────────────────────────────────────────
    heading("5. Panel Admin — Navigasi", 1)
    table(["Menu","Fungsi"],[
        ["Ringkasan","Tampilan ikhtisar semua data dan pintasan cepat"],
        ["Beranda","Edit foto dan deskripsi halaman depan website"],
        ["Informasi","Kelola kegiatan dan pengaturan kontak/pendaftaran"],
        ["Profil","Kelola data pengajar dan kelas"],
        ["Data","Lihat dan kelola semua data pengajar dan santri"],
        ["Akun","Ubah username dan password admin"],
    ])

    # ── Bab 6 ────────────────────────────────────────────────────
    heading("6. Ringkasan (Dashboard)", 1)
    insert_image("11-admin-ringkasan", "Gambar 10 — Dashboard admin bagian atas")
    insert_image("12-admin-ringkasan-bawah", "Gambar 11 — Dashboard admin bagian bawah")

    # ── Bab 7 ────────────────────────────────────────────────────
    heading("7. Kelola Beranda", 1)
    para("Menu: Beranda | URL: /admin/beranda")
    insert_image("13-admin-beranda", "Gambar 12 — Halaman kelola Beranda admin")
    note("Tombol Simpan beranda muncul melayang di sudut kanan bawah dan hanya aktif jika ada perubahan.")

    # ── Bab 8 ────────────────────────────────────────────────────
    heading("8. Kelola Informasi", 1)
    heading("8.1 Dokumentasi Kegiatan", 2)
    insert_image("14-admin-informasi", "Gambar 13 — Tabel dokumentasi kegiatan")
    heading("8.2 Pengaturan Kontak & Pendaftaran", 2)
    insert_image("15-admin-informasi-pengaturan", "Gambar 14 — Form pengaturan kontak dan pendaftaran")
    table(["Field","Keterangan"],[
        ["Link pendaftaran","URL Google Form atau link pendaftaran lainnya"],
        ["Nomor WhatsApp","Format: 08xx... Tombol WhatsApp akan menggunakan nomor ini"],
        ["Instagram","Nama atau URL halaman Instagram TPQ"],
        ["Facebook","Nama atau URL halaman Facebook TPQ"],
        ["Link Google Maps","URL Google Maps ke lokasi TPQ"],
        ["Alamat","Alamat lengkap TPQ yang tampil di footer dan halaman informasi"],
    ])

    # ── Bab 9 ────────────────────────────────────────────────────
    heading("9. Kelola Profil", 1)
    heading("9.1 Data Pengajar", 2)
    insert_image("16-admin-profil", "Gambar 15 — Tabel data pengajar")
    table(["Field","Wajib","Keterangan"],[
        ["Nama lengkap","Ya","Nama lengkap pengajar"],
        ["Jabatan","Tidak","Contoh: Ustadz, Ustadzah"],
        ["Tempat, tanggal lahir","Tidak","Contoh: Bojonegoro, 1 Januari 1990"],
        ["Alamat","Tidak","Alamat tempat tinggal pengajar"],
    ])
    heading("9.2 Data Kelas", 2)
    insert_image("17-admin-profil-kelas", "Gambar 16 — Tabel data kelas")
    table(["Field","Wajib","Keterangan"],[
        ["Nama kelas","Ya","Contoh: Kelas 1, Kelas 2"],
        ["Keterangan","Tidak","Deskripsi singkat materi atau tingkatan"],
    ])
    note("Jika sebuah kelas dihapus, semua santri di kelas tersebut akan otomatis dilepas dari kelas.")

    # ── Bab 10 ───────────────────────────────────────────────────
    heading("10. Kelola Data Santri & Pengajar", 1)
    para("Menu: Data | URL: /admin/data")
    insert_image("18-admin-data", "Gambar 17 — Halaman Data dengan kotak pencarian")
    insert_image("19-admin-data-santri", "Gambar 18 — Tabel data santri")

    # ── Bab 11 ───────────────────────────────────────────────────
    heading("11. Kelola Akun Admin", 1)
    insert_image("20-admin-akun", "Gambar 19 — Halaman kelola akun admin")
    note("Setelah menyimpan, gunakan username dan password baru untuk login berikutnya.")

    # ── Bab 12 ───────────────────────────────────────────────────
    heading("12. Form Tambah & Edit Data", 1)
    insert_image("21-form-tambah-pengajar", "Gambar 20 — Form tambah pengajar")
    insert_image("22-form-tambah-santri",   "Gambar 21 — Form tambah santri")
    insert_image("23-form-tambah-kegiatan", "Gambar 22 — Form tambah kegiatan")

    # ── Bab 13 ───────────────────────────────────────────────────
    heading("13. Keluar dari Panel Admin", 1)
    for t in ["Klik ikon logout di sudut kiri bawah sidebar",
              "Anda akan keluar dan diarahkan ke halaman beranda"]: bullet(t)
    para("Atau tutup browser — sesi otomatis berakhir dan login ulang diperlukan.")

    # ── Bab 14 (Mobile) ──────────────────────────────────────────
    heading("14. Tampilan Mobile", 1)
    para("Website mendukung tampilan mobile. Semua fitur dapat diakses dari perangkat smartphone.")
    insert_image("24-mobile-beranda",  "Gambar 23 — Tampilan mobile Beranda",           width_cm=7)
    insert_image("25-mobile-login",    "Gambar 24 — Tampilan mobile Login",              width_cm=7)
    insert_image("26-mobile-admin",    "Gambar 25 — Tampilan mobile Dashboard admin",   width_cm=7)
    insert_image("27-mobile-sidebar",  "Gambar 26 — Sidebar navigasi admin di mobile",  width_cm=7)

    # ── Bab 15 ───────────────────────────────────────────────────
    heading("15. Catatan Penting", 1)
    heading("Keamanan", 2, before=10)
    for t in ["Jangan bagikan username dan password kepada pihak yang tidak berwenang",
              "Segera ganti password jika merasa akun diakses pihak lain (menu Akun)",
              "Login ulang diperlukan setiap kali browser ditutup atau halaman di-refresh"]: bullet(t)
    heading("Penghapusan Data", 2, before=10)
    para("Penghapusan bersifat permanen. Selalu baca dialog konfirmasi. Data tidak dapat dipulihkan.")
    heading("Foto & Gambar", 2, before=10)
    for t in ["Format: JPG dan PNG","Foto dikompres otomatis saat diunggah",
              "Untuk foto hero gunakan foto lanskap dengan pencahayaan baik"]: bullet(t)
    heading("Nomor WhatsApp", 2, before=10)
    para("Isi tanpa tanda hubung/spasi. Contoh: 085123456789. Sistem otomatis memformat ke tautan WhatsApp.")

    doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Dokumen ini disusun untuk keperluan pengelolaan website TPQ Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro.")
    font(r, size=9, color=(0x59,0x63,0x5b))

    out = OUT_DIR / "MANUAL_BOOK.docx"
    doc.save(str(out))
    print(f"✅  DOCX tersimpan: {out}")


if __name__ == "__main__":
    print("Membangun DOCX dengan screenshot...")
    build_docx()
    print("Membangun PDF dengan screenshot...")
    build_pdf()
    print("Selesai.")
