"""Halaman pendahuluan: informasi dokumen, revisi, kata pengantar, daftar isi."""

from build_manual_lib import CONTENT_W, DARK, GREEN, MUTED


def build_front(m):
    # ---------------------------------------------------------- informasi dokumen
    m.new_section(margins=True, roman=True, start=1, header=False, footer="front")
    m.h1("Informasi Dokumen", page_break=False)
    m.lead(
        "Dokumen ini adalah panduan resmi penggunaan website dan dashboard admin TPQ Hidayatul "
        "Mubtadi'in. Isinya mencakup cara mengakses halaman publik, masuk ke area admin, mengelola "
        "konten, serta merawat data pengajar, kelas, santri, dan akun."
    )

    m.kv_table(
        [
            ("Nama dokumen", "Manual Book Website & Sistem Informasi TPQ Hidayatul Mubtadiin"),
            ("Jenis dokumen", "Panduan pengguna (user manual)"),
            ("Versi", "1.0 (Final)"),
            ("Tanggal terbit", "8 Desember 2026"),
            ("Bahasa", "Indonesia"),
            ("Penyusun", "Tim AXORA — Mata Kuliah Manajemen Proyek TI"),
            ("Diserahkan kepada", "Pengurus TPQ Hidayatul Mubtadi'in, Tlogohaji, Sumberrejo, Bojonegoro"),
            ("Lingkup", "Halaman publik, autentikasi admin, dan seluruh menu dashboard"),
            ("Referensi", "Proposal Pengembangan Website dan Sistem Informasi TPQ (2026)"),
            ("Akun demo", "admin / admin12345"),
        ],
        widths=(4.2, 12.2),
        caption="Identitas dan kendali dokumen.",
        header=("Atribut", "Keterangan"),
    )

    m.h2("Tentang manual ini")
    m.p(
        "Website TPQ Hidayatul Mubtadiin terdiri dari dua bagian yang saling terhubung. Bagian pertama "
        "adalah halaman publik yang dapat dibuka siapa saja untuk melihat profil TPQ, dokumentasi "
        "kegiatan, informasi pendaftaran, dan kontak. Bagian kedua adalah dashboard admin yang hanya "
        "dapat diakses setelah login untuk memperbarui isi website dan data operasional.",
        align="justify",
    )
    m.p(
        "Manual ini disusun mengikuti alur pemakaian sehari-hari: mengenal antarmuka, masuk ke "
        "dashboard, mengubah konten, mengelola data, lalu menangani masalah yang mungkin muncul. "
        "Setiap langkah dilengkapi tangkapan layar dari aplikasi versi 1.0 sehingga pembaca dapat "
        "mencocokkan tampilan di layar dengan penjelasan di buku ini.",
        align="justify",
    )

    m.h2("Cara membaca manual")
    m.bullets(
        [
            ("Teks tebal ", "menunjukkan nama menu, tombol, kolom, atau elemen antarmuka yang perlu dipilih."),
            ("Huruf monospace ", "menunjukkan kode, kunci penyimpanan, atau nilai yang diketik apa adanya."),
            ("Langkah bernomor ", "dikerjakan berurutan dari atas ke bawah."),
            ("Kotak berwarna ", "berisi catatan, tips, peringatan, atau informasi penting yang perlu diperhatikan."),
        ]
    )

    m.table(
        ["Penanda", "Arti", "Tindakan yang disarankan"],
        [
            ["CATATAN", "Informasi tambahan yang membantu pemahaman.", "Baca untuk memperjelas konteks."],
            ["TIPS", "Cara yang lebih cepat atau praktik yang disarankan.", "Terapkan bila sesuai kondisi."],
            ["PENTING", "Informasi yang memengaruhi hasil pekerjaan.", "Pastikan sudah dipahami sebelum melanjutkan."],
            ["PERINGATAN", "Risiko kehilangan data atau kesalahan yang sulit dibatalkan.", "Hentikan langkah dan periksa kembali."],
        ],
        [2.8, 7.2, 6.4],
        caption="Konvensi penanda informasi dalam manual.",
        size=8.7,
    )

    m.callout(
        "note",
        "Catatan versi",
        "Manual ini ditulis untuk versi 1.0 yang menggunakan penyimpanan lokal (localStorage). "
        "Tampilan, teks tombol, dan alur dapat berubah bila aplikasi dikembangkan lebih lanjut. "
        "Periksa nomor versi pada halaman ini sebelum mengikuti panduan.",
    )

    # ---------------------------------------------------------- riwayat revisi
    m.h1("Riwayat Revisi", kicker="Kendali dokumen")
    m.p(
        "Setiap perubahan penting pada manual dicatat di tabel berikut. Nomor versi mengikuti format "
        "MAJOR.MINOR: perubahan besar menaikkan nomor major, sedangkan perbaikan kecil menaikkan "
        "nomor minor.",
        align="justify",
    )
    m.table(
        ["Versi", "Tanggal", "Penyusun", "Ringkasan perubahan", "Status"],
        [
            [
                "1.0",
                "8 Des 2026",
                "Tim AXORA",
                "Terbitan awal: panduan halaman publik, login, dashboard, pengelolaan konten dan data, "
                "troubleshooting, FAQ, dan lampiran.",
                "Final",
            ]
        ],
        [1.5, 2.2, 2.6, 8.4, 1.7],
        caption="Riwayat revisi dokumen.",
        size=8.6,
    )

    m.h2("Persetujuan dan distribusi")
    m.p(
        "Dokumen ini diserahkan bersama aplikasi dan digunakan sebagai acuan pelatihan pengelola TPQ. "
        "Kolom tanda tangan diisi pada saat serah terima.",
    )
    m.table(
        ["Peran", "Nama", "Tanggal", "Tanda tangan"],
        [
            ["Disusun oleh", "Tim AXORA", "8 Desember 2026", ""],
            ["Diperiksa oleh", "Pengurus TPQ", "", ""],
            ["Disetujui oleh", "Kepala TPQ Hidayatul Mubtadi'in", "", ""],
        ],
        [3.6, 5.2, 3.4, 4.2],
        caption="Lembar persetujuan serah terima.",
        size=8.7,
    )
    m.p(
        "Distribusi: pengurus TPQ, operator konten, admin data, dan tim pengembang. Salinan digital "
        "disimpan bersama berkas proposal pada folder dokumentasi proyek.",
        size=9.3,
        color=MUTED,
    )

    # ---------------------------------------------------------- kata pengantar
    m.h1("Kata Pengantar", page_break=True)
    m.p("Assalamu'alaikum warahmatullahi wabarakatuh.", size=10.5, color=GREEN, bold=True)
    m.p(
        "Alhamdulillah, puji syukur kami panjatkan kepada Allah SWT atas selesainya penyusunan Manual "
        "Book Website dan Sistem Informasi TPQ Hidayatul Mubtadiin. Buku ini hadir sebagai teman kerja "
        "bagi pengurus dan pengelola TPQ yang akan menggunakan website untuk memperkenalkan lembaga, "
        "mendokumentasikan kegiatan, dan mengelola data santri.",
        align="justify",
    )
    m.p(
        "Kami memahami bahwa tidak semua pengguna memiliki latar belakang teknis. Karena itu, setiap "
        "bab disusun dengan bahasa yang sederhana, langkah yang pendek, dan tangkapan layar yang jelas. "
        "Pembaca dapat mengikuti manual ini dari awal, atau membuka bab tertentu sesuai kebutuhan. "
        "Daftar isi, daftar gambar, dan daftar tabel disediakan untuk memudahkan pencarian.",
        align="justify",
    )
    m.p(
        "Website ini dibangun sebagai bagian dari pengembangan sistem informasi TPQ yang tertata. "
        "Pada versi 1.0, data disimpan di peramban masing-masing perangkat. Kami menyarankan pembaca "
        "membaca Bab 2 dan Bab 13 terlebih dahulu agar memahami batasan ini sebelum mengelola data "
        "sungguhan.",
        align="justify",
    )
    m.p(
        "Terima kasih kepada Pengurus TPQ Hidayatul Mubtadiin atas arahan dan kesempatan yang diberikan, "
        "serta kepada seluruh pihak yang membantu proses pengembangan. Semoga website ini membawa manfaat "
        "dan memudahkan pelayanan kepada santri dan orang tua.",
        align="justify",
    )
    m.p(
        "Wassalamu'alaikum warahmatullahi wabarakatuh.",
        size=10.5,
        color=GREEN,
        bold=True,
        space_after=16,
    )
    m.p("Bojonegoro, 8 Desember 2026", size=10.2, space_after=1)
    m.p("Tim AXORA", size=10.5, bold=True, color=DARK, space_after=1)
    m.p("Mata Kuliah Manajemen Proyek TI", size=9.2, color=MUTED, space_after=12)

    m.quote(
        "“Sebaik-baik kalian adalah yang belajar Al-Qur'an dan mengajarkannya.”",
        "HR. Bukhari",
    )

    # ---------------------------------------------------------- daftar isi
    m.front_title("Daftar Isi", kicker="Navigasi dokumen")
    m.p(
        "Daftar berikut dibuat otomatis dari judul bab dan subbab. Nomor halaman mengikuti penomoran "
        "pada bagian utama dokumen.",
        size=9.4,
        color=MUTED,
        space_after=10,
    )
    m.toc(
        ' TOC \\o "1-2" \\h \\z \\u ',
        "Daftar isi akan diperbarui saat dokumen dibuka di Microsoft Word.",
        note="Jika nomor halaman belum tampil, klik kanan pada daftar lalu pilih Perbarui Field → "
        "Perbarui seluruh tabel.",
    )

    # ---------------------------------------------------------- daftar gambar
    m.front_title("Daftar Gambar", kicker="Navigasi visual")
    m.p(
        "Tangkapan layar diambil pada resolusi desktop 1440 × 900 piksel dan ponsel 390 × 844 piksel. "
        "Penanda angka merah pada beberapa gambar merujuk pada penjelasan bernomor di teks.",
        size=9.4,
        color=MUTED,
        space_after=10,
    )
    m.toc(' TOC \\h \\z \\c "Gambar" ', "Daftar gambar akan diperbarui.")

    # ---------------------------------------------------------- daftar tabel
    m.front_title("Daftar Tabel", kicker="Navigasi data")
    m.p(
        "Tabel digunakan untuk merangkum daftar menu, referensi kolom, spesifikasi, dan langkah "
        "penanganan masalah agar mudah dipindai.",
        size=9.4,
        color=MUTED,
        space_after=10,
    )
    m.toc(' TOC \\h \\z \\c "Tabel" ', "Daftar tabel akan diperbarui.")
