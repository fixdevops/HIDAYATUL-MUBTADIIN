"""Bagian belakang manual: troubleshooting, FAQ, dan lampiran."""

from build_manual_lib import MUTED


def build_back(m):
    # =====================================================================
    # TROUBLESHOOTING
    # =====================================================================
    m.h1("Penyelesaian Masalah", kicker="BANTUAN")
    m.lead(
        "Bagian ini membantu mengenali masalah yang sering muncul dan mengambil tindakan awal. "
        "Mulailah dari tabel gejala, lalu buka penjelasan rinci bila masalah Anda termasuk di "
        "dalamnya."
    )

    m.h2("Cara memakai bagian ini")
    m.p(
        "Sebelum mengubah apa pun, catat gejala yang terlihat: pesan di layar, halaman yang "
        "dibuka, dan tindakan terakhir yang dilakukan. Informasi ini mempersempit penyebab dan "
        "mencegah tindakan yang justru menghapus data.",
        align="justify",
    )
    m.ordered(
        [
            "Muat ulang halaman dengan Ctrl+F5 atau Cmd+Shift+R.",
            "Pastikan Anda membuka peramban dan perangkat yang sama seperti saat data dibuat.",
            "Periksa apakah ada pesan kesalahan pada formulir atau konsol peramban.",
            "Bandingkan dengan tabel gejala di bawah.",
            "Jika data berisiko hilang, cadangkan terlebih dahulu sebelum mencoba perbaikan.",
        ]
    )

    m.table(
        ["Gejala", "Kemungkinan penyebab", "Solusi"],
        [
            [
                "Perubahan tidak terlihat di website.",
                "Halaman publik belum dimuat ulang atau dibuka di peramban lain.",
                "Muat ulang tab publik. Pastikan alamat dan peramban sama dengan dashboard.",
            ],
            [
                "Data tidak muncul di perangkat lain.",
                "Penyimpanan lokal tidak tersinkronisasi.",
                "Gunakan cadangkan/pulihkan manual atau siapkan backend.",
            ],
            [
                "Login gagal terus.",
                "Salah ketik, Caps Lock aktif, atau kredensial sudah diubah.",
                "Periksa ejaan dan kredensial terbaru. Gunakan tombol Lihat pada kolom password.",
            ],
            [
                "Tombol simpan beranda tidak aktif.",
                "Belum ada perubahan pada formulir.",
                "Ubah salah satu foto atau deskripsi; tombol akan aktif.",
            ],
            [
                "Pesan “wajib diisi” muncul.",
                "Kolom bertanda bintang dikosongkan.",
                "Isi kolom tersebut, lalu simpan kembali.",
            ],
            [
                "Foto gagal tampil setelah diunggah.",
                "Berkas bukan gambar, rusak, atau kuota penyimpanan penuh.",
                "Gunakan JPG/PNG yang valid dan lebih kecil. Kurangi foto lain bila perlu.",
            ],
            [
                "Perubahan hilang setelah halaman dimuat ulang.",
                "Kuota localStorage penuh atau mode penyamaran.",
                "Kurangi data/foto, keluar dari mode penyamaran, dan cadangkan data.",
            ],
            [
                "Santri kehilangan kelas.",
                "Kelas tempat santri berada telah dihapus.",
                "Buka Data, edit santri, lalu pilih kelas baru.",
            ],
            [
                "Halaman menampilkan 404.",
                "Alamat salah atau halaman sudah dipindahkan.",
                "Kembali ke beranda melalui tombol yang tersedia atau gunakan menu.",
            ],
            [
                "Peta atau formulir tidak terbuka.",
                "Tidak ada koneksi internet atau tautan eksternal bermasalah.",
                "Periksa koneksi dan tautan pada menu Informasi.",
            ],
            [
                "Notifikasi sukses tidak terlihat.",
                "Notifikasi sudah hilang setelah sekitar 4,6 detik.",
                "Periksa hasil di halaman publik; penyimpanan biasanya tetap berhasil.",
            ],
            [
                "Dashboard terbuka tanpa login.",
                "Sesi sebelumnya masih aktif di perangkat.",
                "Gunakan logout. Hindari dashboard pada perangkat bersama tanpa keluar.",
            ],
        ],
        [5.2, 5.6, 5.6],
        caption="Gejala umum, penyebab, dan solusi awal.",
        size=8.2,
    )

    m.h2("Data tidak muncul di perangkat lain")
    m.p(
        "Aplikasi versi 1.0 tidak memiliki server pusat. Data tersimpan di localStorage peramban, "
        "sehingga komputer A dan ponsel B memiliki data masing-masing. Ini bukan kerusakan, "
        "melainkan batasan desain.",
        align="justify",
    )
    m.p(
        "Untuk memindahkan data, cadangkan dari perangkat lama lalu pulihkan di perangkat baru "
        "sesuai Bab 14. Jika pekerjaan melibatkan beberapa pengelola secara rutin, ajukan "
        "pengembangan backend kepada tim teknis agar data tersimpan terpusat.",
        align="justify",
    )

    m.h2("Perubahan tidak terlihat di halaman publik")
    m.p(
        "Periksa tiga hal: apakah tombol simpan sudah ditekan, apakah notifikasi sukses muncul, "
        "dan apakah halaman publik dibuka di peramban yang sama. Setelah itu, muat ulang halaman "
        "publik. Jika masih tidak berubah, buka Developer Tools dan periksa apakah data pada "
        "kunci tpq-data-v3 sudah sesuai.",
        align="justify",
    )
    m.p(
        "Perlu diingat bahwa beberapa teks bersifat statis dan tidak diambil dari data, misalnya "
        "judul besar di beranda. Perubahan teks statis memerlukan penyuntingan kode oleh tim "
        "teknis.",
        align="justify",
    )

    m.h2("Penyimpanan penuh")
    m.p(
        "Foto berukuran besar adalah penyebab paling umum. Meskipun aplikasi mengompres gambar, "
        "banyak foto tetap dapat memenuhi kuota localStorage yang umumnya sekitar 5 MB per origin. "
        "Gejalanya adalah perubahan yang tampak berhasil tetapi kembali setelah muat ulang.",
        align="justify",
    )
    m.ordered(
        [
            "Cadangkan data terlebih dahulu.",
            "Hapus kegiatan lama yang fotonya besar atau tidak lagi relevan.",
            "Ganti foto beranda dengan versi yang lebih kecil.",
            "Hindari mengunggah beberapa foto besar sekaligus.",
            "Muat ulang halaman dan uji penyimpanan dengan satu perubahan kecil.",
        ]
    )

    m.h2("Lupa username atau password")
    m.p(
        "Tidak ada pemulihan melalui surel pada versi 1.0. Jika kredensial masih diingat sebagian, "
        "coba variasi ejaan dan periksa apakah menu Akun pernah diubah. Jika benar-benar hilang, "
        "data harus direset—dan tindakan ini menghapus seluruh data aplikasi di peramban "
        "tersebut.",
        align="justify",
    )
    m.callout(
        "warn",
        "Cadangkan sebelum reset",
        "Jangan menghapus data situs sebelum menyalin nilai tpq-data-v3. Tanpa cadangan, data "
        "santri, kegiatan, dan pengaturan akan hilang permanen.",
    )

    m.h2("Melaporkan masalah")
    m.p(
        "Bila masalah tidak terselesaikan, siapkan informasi berikut untuk tim teknis: peramban "
        "dan versinya, sistem operasi, halaman yang bermasalah, langkah yang dilakukan sebelum "
        "masalah muncul, pesan kesalahan, dan tangkapan layar. Jangan mengirimkan berkas cadangan "
        "yang berisi data pribadi melalui saluran umum.",
        align="justify",
    )

    # =====================================================================
    # FAQ
    # =====================================================================
    m.h1("Pertanyaan yang Sering Diajukan", kicker="FAQ")
    m.lead(
        "Kumpulan pertanyaan berikut merangkum hal yang paling sering ditanyakan pengelola baru. "
        "Jawaban disusun singkat agar mudah dipindai."
    )

    m.h3("Apakah data tersimpan di server?")
    m.p(
        "Belum. Pada versi 1.0, seluruh data tersimpan di localStorage peramban. Tidak ada server "
        "pusat, sehingga data tidak otomatis tersedia di perangkat lain.",
        align="justify",
    )

    m.h3("Apakah website bisa dibuka dari ponsel?")
    m.p(
        "Bisa. Tampilan menyesuaikan lebar layar dan navigasi berubah menjadi menu lipat. Namun, "
        "data yang terlihat di ponsel adalah data yang tersimpan di peramban ponsel tersebut, "
        "kecuali data dipulihkan dari cadangan.",
        align="justify",
    )

    m.h3("Berapa akun administrator yang tersedia?")
    m.p(
        "Satu akun. Username dan password dapat diubah melalui menu Akun, tetapi belum ada "
        "dukungan multi-pengguna dengan peran berbeda.",
        align="justify",
    )

    m.h3("Bagaimana mengganti judul besar di beranda?")
    m.p(
        "Judul besar bukan bagian dari data yang dapat diedit di dashboard. Untuk mengubahnya, "
        "tim teknis perlu menyunting kode aplikasi. Yang dapat diubah melalui menu Beranda adalah "
        "foto dan dua deskripsi.",
        align="justify",
    )

    m.h3("Mengapa beranda hanya menampilkan tiga kegiatan?")
    m.p(
        "Beranda sengaja menampilkan tiga kegiatan terbaru agar halaman tidak terlalu panjang. "
        "Seluruh kegiatan tetap tersedia di halaman Informasi. Kegiatan baru akan muncul lebih "
        "dahulu di beranda.",
        align="justify",
    )

    m.h3("Apakah foto otomatis dikompres?")
    m.p(
        "Ya. Jika foto lebih besar dari 1400 piksel atau ukurannya melebihi 350 KB, aplikasi "
        "memperkecil dan menyimpannya sebagai JPEG. Meskipun demikian, sebaiknya tetap gunakan "
        "foto yang wajar agar kuota penyimpanan tidak cepat penuh.",
        align="justify",
    )

    m.h3("Bagaimana cara mencadangkan data?")
    m.p(
        "Belum ada tombol ekspor. Cadangan dapat dibuat dengan menyalin nilai tpq-data-v3 dari "
        "Developer Tools, seperti dijelaskan pada Bab 14. Simpan berkas cadangan di tempat aman "
        "karena memuat data pribadi.",
        align="justify",
    )

    m.h3("Apakah menghapus kelas menghapus santrinya?")
    m.p(
        "Tidak. Santri tetap ada, tetapi kelasnya menjadi “Tanpa kelas”. Pindahkan santri ke kelas "
        "lain terlebih dahulu bila kelas tersebut akan dihapus.",
        align="justify",
    )

    m.h3("Mengapa perubahan hilang setelah menutup peramban?")
    m.p(
        "Kemungkinan Anda memakai mode penyamaran, kuota penyimpanan penuh, atau data situs "
        "dibersihkan. Periksa ketiga hal tersebut dan cadangkan data sebelum melakukan "
        "pembersihan.",
        align="justify",
    )

    m.h3("Apakah perlu koneksi internet?")
    m.p(
        "Aplikasi dasar dapat berjalan tanpa internet setelah dimuat, tetapi peta Google Maps, "
        "formulir pendaftaran eksternal, dan tautan WhatsApp memerlukan koneksi. Untuk penggunaan "
        "nyata, hosting juga memerlukan koneksi.",
        align="justify",
    )

    m.h3("Bagaimana menampilkan lebih dari satu admin?")
    m.p(
        "Fitur multi-admin belum tersedia. Jika kebutuhan ini penting, ajukan pengembangan "
        "backend dengan sistem peran dan hak akses kepada tim teknis.",
        align="justify",
    )

    m.h3("Apa yang harus dilakukan sebelum website dipublikasikan?")
    m.p(
        "Ganti data contoh (nomor WhatsApp, tautan pendaftaran, alamat), ubah password demo, hapus "
        "data uji, unggah foto resmi, uji tampilan ponsel, dan siapkan cadangan awal. Daftar "
        "lengkapnya ada pada Bab 14 dan Lampiran D.",
        align="justify",
    )

    # =====================================================================
    # LAMPIRAN A — PETA RUTE
    # =====================================================================
    m.h1("Lampiran A — Peta Rute Aplikasi", kicker="LAMPIRAN A")
    m.p(
        "Tabel berikut merangkum seluruh rute yang tersedia pada versi 1.0. Rute admin hanya dapat "
        "dibuka setelah login; bila sesi tidak aktif, aplikasi mengarahkan ke halaman masuk.",
        align="justify",
    )
    m.table(
        ["Rute", "Halaman / fungsi", "Akses", "Sumber data"],
        [
            ["/", "Beranda publik", "Terbuka", "home, settings, teachers, classes, students, activities"],
            ["/informasi", "Dokumentasi dan pendaftaran", "Terbuka", "activities, settings"],
            ["/profil", "Profil pengajar dan kelas", "Terbuka", "teachers, classes, students"],
            ["/login", "Masuk administrator", "Terbuka", "user"],
            ["/admin", "Pengalihan ke Ringkasan", "Perlu login", "—"],
            ["/admin/ringkasan", "Dashboard ringkasan", "Perlu login", "teachers, students, classes, activities, home"],
            ["/admin/beranda", "Pengaturan beranda", "Perlu login", "home"],
            ["/admin/informasi", "Kegiatan dan pengaturan kontak", "Perlu login", "activities, settings"],
            ["/admin/profil", "Pengajar dan kelas", "Perlu login", "teachers, classes, students"],
            ["/admin/data", "Data lengkap pengajar dan santri", "Perlu login", "teachers, students, classes"],
            ["/admin/akun", "Pengaturan akun", "Perlu login", "user"],
            ["/admin/teachers/create", "Formulir tambah pengajar", "Perlu login", "teachers"],
            ["/admin/teachers/:id/edit", "Formulir edit pengajar", "Perlu login", "teachers"],
            ["/admin/classes/create", "Formulir tambah kelas", "Perlu login", "classes"],
            ["/admin/classes/:id/edit", "Formulir edit kelas", "Perlu login", "classes"],
            ["/admin/students/create", "Formulir tambah santri", "Perlu login", "students, classes"],
            ["/admin/students/:id/edit", "Formulir edit santri", "Perlu login", "students, classes"],
            ["/admin/activities/create", "Formulir tambah kegiatan", "Perlu login", "activities"],
            ["/admin/activities/:id/edit", "Formulir edit kegiatan", "Perlu login", "activities"],
            ["*", "Halaman 404", "Terbuka", "—"],
        ],
        [5.0, 5.6, 2.6, 3.2],
        caption="Peta rute lengkap aplikasi versi 1.0.",
        size=8.0,
    )
    m.p(
        "Formulir tambah dan edit menerima parameter back untuk menentukan halaman tujuan setelah "
        "disimpan atau dibatalkan. Nilai yang dikenali adalah profil, data, dan informasi. Bila "
        "parameter tidak ada, aplikasi memakai halaman asal sesuai jenis data.",
        align="justify",
    )

    # =====================================================================
    # LAMPIRAN B — REFERENSI KOLOM
    # =====================================================================
    m.h1("Lampiran B — Referensi Kolom Formulir", kicker="LAMPIRAN B")
    m.p(
        "Lampiran ini merangkum seluruh kolom yang muncul di formulir dashboard, termasuk kolom "
        "wajib dan jenis isiannya. Gunakan tabel ini sebagai daftar periksa saat mengisi data.",
        align="justify",
    )
    m.table(
        ["Formulir", "Kolom", "Wajib", "Jenis", "Catatan"],
        [
            ["Beranda", "Foto bagian utama", "Tidak", "Gambar", "Rasio lanskap; otomatis dikompres."],
            ["Beranda", "Deskripsi utama", "Tidak", "Teks panjang", "Tampil di bawah judul sambutan."],
            ["Beranda", "Foto bagian kedua", "Tidak", "Gambar", "Foto pendukung blok Tentang kami."],
            ["Beranda", "Deskripsi kedua", "Tidak", "Teks panjang", "Penjelasan pendekatan TPQ."],
            ["Kegiatan", "Judul kegiatan", "Ya", "Teks", "Pesan wajib: “Judul kegiatan wajib diisi.”"],
            ["Kegiatan", "Deskripsi", "Tidak", "Teks panjang", "1–3 kalimat."],
            ["Kegiatan", "Foto kegiatan", "Tidak", "Gambar", "JPG/PNG; otomatis dioptimalkan."],
            ["Pengajar", "Nama lengkap", "Ya", "Teks", "Tampil di halaman Profil."],
            ["Pengajar", "Jabatan", "Tidak", "Teks", "Ustadz / Ustadzah."],
            ["Pengajar", "Tempat, tanggal lahir", "Tidak", "Teks", "Untuk administrasi."],
            ["Pengajar", "Alamat", "Tidak", "Teks panjang", "Untuk administrasi."],
            ["Kelas", "Nama kelas", "Ya", "Teks", "Gunakan penomoran yang konsisten."],
            ["Kelas", "Keterangan", "Tidak", "Teks", "Materi atau catatan singkat."],
            ["Santri", "Nama lengkap", "Ya", "Teks", "Tampil di tabel dan statistik."],
            ["Santri", "Tempat, tanggal lahir", "Tidak", "Teks", "Untuk administrasi."],
            ["Santri", "Alamat", "Tidak", "Teks panjang", "Desa dan kecamatan."],
            ["Santri", "Kelas", "Tidak", "Pilihan", "Daftar kelas atau Tanpa kelas."],
            ["Pengaturan", "Link pendaftaran", "Tidak", "Teks", "Google Form atau tautan pendaftaran."],
            ["Pengaturan", "Nomor WhatsApp", "Tidak", "Teks", "Dinormalisasi menjadi tautan wa.me."],
            ["Pengaturan", "Instagram", "Tidak", "Teks", "Nama akun atau URL lengkap."],
            ["Pengaturan", "Facebook", "Tidak", "Teks", "Nama halaman atau URL lengkap."],
            ["Pengaturan", "Link Google Maps", "Tidak", "Teks", "Tautan peta lokasi."],
            ["Pengaturan", "Alamat", "Tidak", "Teks panjang", "Tampil di footer dan pendaftaran."],
            ["Akun", "Username baru", "Tidak", "Teks", "Kosongkan bila tidak diubah."],
            ["Akun", "Password baru", "Tidak", "Password", "Minimal 6 karakter."],
        ],
        [2.6, 4.2, 1.4, 2.6, 5.6],
        caption="Referensi kolom formulir dashboard.",
        size=7.9,
    )

    # =====================================================================
    # LAMPIRAN C — GLOSARIUM
    # =====================================================================
    m.h1("Lampiran C — Daftar Istilah", kicker="LAMPIRAN C")
    m.p(
        "Istilah berikut muncul di manual atau di antarmuka aplikasi. Pemahaman singkat tentang "
        "istilah ini membantu komunikasi antara pengurus dan tim teknis.",
        align="justify",
    )
    m.table(
        ["Istilah", "Arti dalam konteks aplikasi"],
        [
            ["TPQ", "Taman Pendidikan Al-Qur'an, lembaga tempat santri belajar membaca Al-Qur'an."],
            ["Santri", "Peserta didik yang terdaftar di TPQ."],
            ["Pengajar", "Ustadz atau ustadzah yang membimbing santri."],
            ["Kelas", "Kelompok bimbingan yang memiliki nama dan keterangan."],
            ["Dashboard", "Area admin yang hanya dapat diakses setelah login."],
            ["Rute / URL", "Alamat halaman, misalnya /admin/data."],
            ["localStorage", "Penyimpanan kecil di peramban untuk menyimpan data sebagai teks."],
            ["JSON", "Format teks terstruktur yang dipakai untuk menyimpan data aplikasi."],
            ["Kunci (key)", "Nama penanda data di localStorage, misalnya tpq-data-v3."],
            ["Sesi", "Keadaan sudah login yang ditandai sampai logout."],
            ["Toast", "Notifikasi kecil yang muncul sebentar di kanan bawah."],
            ["Lightbox", "Lapisan gelap untuk menampilkan foto berukuran besar."],
            ["Responsif", "Tampilan yang menyesuaikan ukuran layar."],
            ["Data URL", "Cara menyimpan gambar sebagai teks di dalam data aplikasi."],
            ["Seed", "Data contoh awal yang dipakai saat aplikasi pertama dibuka."],
            ["Build", "Proses menyiapkan berkas aplikasi untuk produksi."],
            ["Hosting", "Layanan tempat aplikasi dipasang agar dapat diakses publik."],
            ["Backend", "Layanan server yang menyimpan data terpusat; belum ada pada versi 1.0."],
            ["CRUD", "Singkatan dari create, read, update, delete—menambah, membaca, mengubah, menghapus."],
        ],
        [3.6, 12.8],
        caption="Daftar istilah yang dipakai dalam manual.",
        size=8.5,
    )

    # =====================================================================
    # LAMPIRAN D — CHECKLIST
    # =====================================================================
    m.h1("Lampiran D — Daftar Periksa Pengelolaan", kicker="LAMPIRAN D")
    m.p(
        "Gunakan daftar periksa ini secara berkala. Centang kotak di kolom kiri setelah pekerjaan "
        "selesai dan simpan salinan yang sudah ditandatangani bila diperlukan.",
        align="justify",
    )
    m.table(
        ["✓", "Pekerjaan", "Frekuensi", "Penanggung jawab"],
        [
            ["□", "Memeriksa kegiatan terbaru dan menghapus data uji.", "Harian", "Operator konten"],
            ["□", "Mencadangkan data tpq-data-v3.", "Mingguan", "Admin data"],
            ["□", "Memeriksa jumlah santri per kelas.", "Mingguan", "Admin data"],
            ["□", "Memperbarui foto beranda bila ada kegiatan baru.", "Bulanan", "Operator konten"],
            ["□", "Memeriksa tautan pendaftaran dan nomor WhatsApp.", "Bulanan", "Operator konten"],
            ["□", "Mengganti password administrator.", "Semester", "Pengelola akun"],
            ["□", "Meninjau data pengajar dan kelas.", "Semester", "Pengurus"],
            ["□", "Menguji tampilan di ponsel dan desktop.", "Sebelum publikasi", "Tim teknis"],
            ["□", "Memastikan password demo sudah diganti.", "Sebelum publikasi", "Pengelola akun"],
            ["□", "Menyiapkan cadangan awal dan prosedur pemulihan.", "Sebelum publikasi", "Tim teknis"],
        ],
        [1.2, 8.2, 3.6, 3.4],
        caption="Daftar periksa pengelolaan website.",
        size=8.5,
    )

    m.h2("Kontak dan dukungan")
    m.p(
        "Untuk bantuan teknis, hubungi Tim AXORA melalui pengurus TPQ. Sertakan informasi "
        "peramban, halaman yang bermasalah, langkah yang telah dicoba, dan tangkapan layar. Untuk "
        "urusan data santri, gunakan saluran resmi TPQ dan hindari mengirim berkas cadangan "
        "melalui saluran umum.",
        align="justify",
    )
    m.p(
        "TPQ Hidayatul Mubtadiin  ·  Jl. Sutodongso, Desa Tlogohaji (RT 03 / RW 01), Kecamatan "
        "Sumberrejo, Bojonegoro, Jawa Timur.",
        size=9.2,
        color=MUTED,
    )
