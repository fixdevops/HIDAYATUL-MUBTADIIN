"""Isi bab 4-7 Manual Book TPQ Hidayatul Mubtadiin."""


def build_part2(m):
    # =====================================================================
    # BAB 4 — BERANDA
    # =====================================================================
    m.h1("Menjelajahi Halaman Beranda", kicker="BAB 4")
    m.lead(
        "Beranda adalah halaman pertama yang dilihat pengunjung. Di sinilah kesan awal TPQ "
        "dibentuk: sambutan yang hangat, statistik singkat, program kelas, dokumentasi terbaru, "
        "dan ajakan mendaftar. Bab ini menjelaskan setiap bagian agar pengelola tahu apa yang "
        "sedang dilihat pengunjung."
    )

    m.h2("4.1 Struktur halaman")
    m.p(
        "Halaman beranda tersusun dari beberapa bagian yang berurutan dari atas ke bawah. "
        "Gambar berikut memperlihatkan tampilan bagian atas beserta empat penanda utama. Angka "
        "merah pada gambar merujuk pada daftar di bawahnya.",
        align="justify",
    )
    m.figure(
        "01-beranda-annot.jpg",
        "Bagian atas beranda dengan penanda navigasi, tombol daftar, statistik, dan tombol WhatsApp.",
        width=16.0,
    )
    m.ordered(
        [
            ("Navigasi utama. ", "Menu Beranda, Informasi, dan Profil untuk berpindah halaman."),
            ("Tombol Daftar sekarang. ", "Mengarahkan pengunjung ke formulir pendaftaran atau ke bagian pendaftaran."),
            ("Statistik singkat. ", "Menampilkan jumlah santri, kelas, dan pengajar yang dihitung dari data."),
            ("Tombol WhatsApp. ", "Mengambang di kanan bawah dan membuka percakapan langsung."),
        ]
    )
    m.p(
        "Di bagian paling atas, header menampilkan logo, nama TPQ, menu navigasi, tautan Kontak, "
        "tautan Masuk, dan tombol Daftar. Header tetap terlihat saat halaman digulir sehingga "
        "pengunjung dapat berpindah halaman kapan saja. Pada layar kecil, menu berubah menjadi "
        "tombol hamburger.",
        align="justify",
    )

    m.h2("4.2 Sambutan dan statistik")
    m.p(
        "Bagian pembuka memuat judul besar “Tumbuh dekat Al-Qur'an, dengan tenang.”, deskripsi "
        "singkat, dua tombol utama, dan statistik. Deskripsi diambil dari kolom deskripsi beranda "
        "yang dapat diubah melalui dashboard. Judul besar bersifat tetap dan hanya berubah bila "
        "kode aplikasi disunting oleh tim teknis.",
        align="justify",
    )
    m.p(
        "Statistik santri, kelas, dan pengajar dihitung otomatis dari data yang tersimpan. Bila "
        "Anda menambah atau menghapus data, angka pada bagian ini ikut berubah setelah halaman "
        "dimuat ulang. Tombol “Daftar sekarang” mengarah ke tautan pendaftaran yang diatur pada "
        "menu Informasi, sedangkan “Kenali pengajar kami” membuka halaman Profil.",
        align="justify",
    )
    m.callout(
        "note",
        "Angka contoh",
        "Data awal berisi 110 santri, 6 kelas, dan 5 pengajar. Angka pada tangkapan layar dapat "
        "berbeda dengan data di perangkat Anda.",
    )

    m.h2("4.3 Tentang kami")
    m.p(
        "Bagian “Ruang tumbuh yang hangat untuk belajar Al-Qur'an” memperkenalkan pendekatan TPQ. "
        "Di sisi kiri terdapat foto pendukung, sedangkan di sisi kanan terdapat penjelasan dan "
        "tiga poin bimbingan. Foto dan penjelasan ini berasal dari konten beranda yang dikelola "
        "melalui dashboard.",
        align="justify",
    )
    m.figure(
        "02-beranda-tentang.jpg",
        "Bagian tentang kami dengan foto pendukung, penjelasan, dan tiga poin bimbingan.",
        width=16.0,
    )
    m.p(
        "Di bawah penjelasan terdapat tombol “Lihat profil TPQ” dan tautan “Dokumentasi kegiatan”. "
        "Keduanya mengarah ke halaman lain yang masih berada dalam situs, sehingga pengunjung "
        "tidak kehilangan konteks.",
        align="justify",
    )

    m.h2("4.4 Program dan kelas")
    m.p(
        "Bagian “Satu langkah kecil, satu ayat demi ayat” menampilkan daftar kelas yang tersedia. "
        "Setiap baris memuat nama kelas, keterangan singkat, dan jumlah santri pada kelas "
        "tersebut. Jumlah santri dihitung dari relasi antara data santri dan data kelas.",
        align="justify",
    )
    m.figure(
        "03-beranda-kelas.jpg",
        "Daftar program dan kelas beserta keterangan serta jumlah santri.",
        width=16.0,
    )
    m.p(
        "Karena daftar ini membaca data kelas, perubahan nama atau keterangan kelas di dashboard "
        "akan tampil di sini. Jika sebuah kelas belum memiliki keterangan, aplikasi menampilkan "
        "teks pengganti “Kelas bimbingan membaca Al-Qur'an.” agar tampilan tetap rapi.",
        align="justify",
    )

    m.h2("4.5 Dokumentasi terbaru")
    m.p(
        "Bagian “Keseharian di kelas kami” menampilkan maksimal tiga kegiatan terbaru. Setiap "
        "kartu memuat foto, judul, dan deskripsi singkat. Klik salah satu kartu untuk membuka "
        "halaman Informasi. Kegiatan yang lebih lengkap selalu dapat dilihat di halaman "
        "Informasi.",
        align="justify",
    )
    m.figure(
        "04-beranda-galeri.jpg",
        "Tiga kartu dokumentasi kegiatan terbaru di halaman beranda.",
        width=16.0,
    )
    m.p(
        "Urutan kegiatan mengikuti data terbaru di daftar. Kegiatan yang baru ditambahkan akan "
        "muncul lebih dahulu, sehingga beranda selalu terasa segar tanpa perlu menyunting "
        "tampilan. Jika belum ada kegiatan, bagian ini menampilkan area kosong yang tetap rapi.",
        align="justify",
    )

    m.h2("4.6 Ajakan mendaftar dan footer")
    m.p(
        "Menjelang akhir halaman, pengunjung disambut ajakan “Penerimaan santri baru telah "
        "dibuka.” dengan dua pilihan: membuka formulir pendaftaran atau menghubungi WhatsApp. "
        "Keduanya memakai pengaturan yang sama dengan halaman Informasi.",
        align="justify",
    )
    m.figure(
        "05-beranda-daftar.jpg",
        "Ajakan mendaftar dengan tombol formulir dan WhatsApp.",
        width=16.0,
    )
    m.p(
        "Footer menutup halaman dengan identitas TPQ, alamat, navigasi tambahan, kontak sosial, "
        "peta lokasi, dan hak cipta. Peta dimuat dari layanan Google Maps, sehingga memerlukan "
        "koneksi internet. Tautan “Buka di Google Maps” membuka lokasi di tab baru.",
        align="justify",
    )
    m.figure(
        "06-footer.jpg",
        "Footer dengan identitas, navigasi, kontak sosial, peta, dan hak cipta.",
        width=16.0,
    )

    m.table(
        ["Bagian beranda", "Sumber data", "Dapat diubah dari"],
        [
            ["Judul besar dan label kecil", "Kode aplikasi", "Penyuntingan kode oleh tim teknis"],
            ["Deskripsi sambutan", "home.deskripsi_1", "Admin → Beranda"],
            ["Foto sambutan", "home.foto_1", "Admin → Beranda"],
            ["Statistik santri/kelas/pengajar", "Data santri, kelas, pengajar", "Menu Data dan Profil"],
            ["Tentang kami", "home.deskripsi_2 dan home.foto_2", "Admin → Beranda"],
            ["Program kelas", "Data kelas dan santri", "Admin → Profil"],
            ["Dokumentasi terbaru", "Tiga kegiatan pertama", "Admin → Informasi"],
            ["Ajakan mendaftar", "settings.link_daftar dan settings.whatsapp", "Admin → Informasi"],
        ],
        [4.8, 6.4, 5.2],
        caption="Sumber data setiap bagian beranda.",
        size=8.5,
    )

    m.callout(
        "tip",
        "Jaga konsistensi foto",
        "Gunakan foto lanskap yang cerah untuk bagian sambutan dan foto potret untuk bagian "
        "tentang kami. Konsistensi rasio membuat halaman terlihat rapi di desktop maupun ponsel.",
    )

    m.callout(
        "important",
        "Poin penting Bab 4",
        "Beranda merangkum data dari beberapa menu. Untuk mengubah angka, ubah datanya; untuk "
        "mengubah foto dan dua paragraf utama, gunakan menu Beranda. Judul besar tidak dapat "
        "diubah dari dashboard.",
    )

    # =====================================================================
    # BAB 5 — INFORMASI
    # =====================================================================
    m.h1("Halaman Informasi & Pendaftaran", kicker="BAB 5")
    m.lead(
        "Halaman Informasi adalah pusat dokumentasi dan pintu pendaftaran. Pengunjung dapat "
        "melihat foto kegiatan dalam ukuran besar, membaca keterangan, lalu memilih formulir "
        "online atau WhatsApp."
    )

    m.h2("5.1 Bagian atas halaman")
    m.p(
        "Halaman dibuka dengan judul “Dokumentasi kegiatan”, penjelasan singkat, dan dua chip "
        "informasi: jumlah kegiatan serta lokasi Tlogohaji–Sumberrejo. Di kanan bawah, tombol "
        "WhatsApp tetap tersedia seperti pada halaman lain.",
        align="justify",
    )
    m.figure(
        "07-informasi-annot.jpg",
        "Bagian atas halaman Informasi dengan penanda judul, kartu dokumentasi, dan tombol WhatsApp.",
        width=16.0,
    )
    m.ordered(
        [
            ("Judul halaman. ", "Menegaskan bahwa halaman ini berisi dokumentasi kegiatan."),
            ("Kartu dokumentasi. ", "Klik kartu untuk membuka foto dalam lightbox."),
            ("Tombol WhatsApp. ", "Menghubungi pengelola tanpa meninggalkan halaman."),
        ]
    )

    m.h2("5.2 Galeri dokumentasi")
    m.p(
        "Dokumentasi ditampilkan dalam grid dua kolom pada layar lebar dan satu kolom pada layar "
        "kecil. Setiap kartu memuat foto, label “Dokumentasi” dengan nomor urut, judul kegiatan, "
        "dan deskripsi singkat. Bila foto belum diunggah, aplikasi menampilkan kotak pengganti "
        "dengan ikon gambar.",
        align="justify",
    )
    m.figure(
        "08-informasi-galeri.jpg",
        "Grid dokumentasi kegiatan beserta judul dan deskripsi singkat.",
        width=16.0,
    )
    m.p(
        "Jumlah kegiatan pada chip dihitung otomatis. Menambah atau menghapus kegiatan di "
        "dashboard akan mengubah jumlah tersebut. Urutan tampilan mengikuti urutan data, dengan "
        "kegiatan terbaru muncul lebih dahulu.",
        align="justify",
    )

    m.h2("5.3 Melihat foto lebih besar")
    m.p(
        "Klik salah satu kartu untuk membuka lightbox, yaitu lapisan gelap yang menampilkan foto "
        "berukuran besar beserta judul dan deskripsi. Lightbox membantu pengunjung mengamati "
        "detail tanpa berpindah halaman.",
        align="justify",
    )
    m.figure(
        "09-informasi-lightbox.jpg",
        "Lightbox dokumentasi dengan tombol tutup, navigasi sebelumnya/berikutnya, dan keterangan foto.",
        width=16.0,
    )
    m.table(
        ["Kontrol", "Cara memakai", "Hasil"],
        [
            ["Tombol tutup (×)", "Klik ikon silang di kanan atas.", "Lightbox ditutup dan halaman kembali seperti semula."],
            ["Panah kiri/kanan", "Klik tombol panah di sisi foto.", "Berpindah ke dokumentasi sebelumnya atau berikutnya."],
            ["Klik latar gelap", "Klik area gelap di luar foto.", "Lightbox ditutup."],
            ["Tombol Esc", "Tekan Esc pada papan tombol.", "Lightbox ditutup."],
            ["Tombol panah papan tombol", "Tekan ← atau →.", "Berpindah dokumentasi tanpa mengklik."],
        ],
        [4.0, 6.6, 5.8],
        caption="Kontrol pada lightbox dokumentasi.",
        size=8.6,
    )
    m.callout(
        "tip",
        "Navigasi cepat",
        "Saat memperlihatkan dokumentasi kepada orang tua, gunakan tombol panah papan tombol "
        "agar perpindahan foto terasa lebih cepat dan tidak perlu mengarahkan kursor.",
    )

    m.h2("5.4 Informasi pendaftaran")
    m.p(
        "Di bagian bawah halaman terdapat dua pilihan pendaftaran. Kartu pertama membuka "
        "formulir online, sedangkan kartu kedua membuka percakapan WhatsApp. Di bawahnya "
        "ditampilkan alamat lengkap untuk pengunjung yang ingin datang langsung.",
        align="justify",
    )
    m.figure(
        "10-informasi-daftar.jpg",
        "Bagian pendaftaran dengan pilihan formulir online, WhatsApp, dan alamat lokasi.",
        width=16.0,
    )
    m.p(
        "Kartu formulir hanya muncul jika tautan pendaftaran diisi. Kartu WhatsApp hanya muncul "
        "jika nomor WhatsApp tersedia. Jika keduanya kosong, bagian pendaftaran tidak menampilkan "
        "tombol apa pun; karena itu, pastikan pengaturan kontak sudah diisi sebelum website "
        "dipublikasikan.",
        align="justify",
    )

    m.h2("5.5 Keadaan kosong")
    m.p(
        "Apabila belum ada dokumentasi, halaman menampilkan pesan “Dokumentasi akan segera "
        "hadir” beserta penjelasan bahwa foto akan tampil setelah ditambahkan pengelola. Keadaan "
        "ini bukan kesalahan; ia memberi tahu pengunjung bahwa konten sedang disiapkan.",
        align="justify",
    )

    m.callout(
        "important",
        "Poin penting Bab 5",
        "Halaman Informasi membaca daftar kegiatan dan pengaturan kontak. Klik kartu untuk "
        "membuka lightbox; gunakan Esc atau panah untuk bernavigasi. Tautan pendaftaran dan nomor "
        "WhatsApp harus diisi agar tombol tampil.",
    )

    # =====================================================================
    # BAB 6 — PROFIL & MOBILE
    # =====================================================================
    m.h1("Halaman Profil & Tampilan Mobile", kicker="BAB 6")
    m.lead(
        "Halaman Profil memperkenalkan orang-orang yang mendampingi santri dan kelas yang sedang "
        "berjalan. Bab ini juga membahas tampilan ponsel, karena sebagian besar orang tua akan "
        "membuka website dari perangkat genggam."
    )

    m.h2("6.1 Kepala halaman dan statistik")
    m.p(
        "Halaman Profil dibuka dengan judul “Mengenal pengajar kami”, penjelasan singkat, dan tiga "
        "chip statistik: jumlah pengajar, jumlah kelas, dan jumlah santri. Angka-angka ini berasal "
        "dari data yang sama dengan dashboard.",
        align="justify",
    )
    m.figure(
        "11-profil-atas.jpg",
        "Kepala halaman Profil dengan judul, penjelasan, statistik, dan kartu tim pengajar.",
        width=16.0,
    )

    m.h2("6.2 Tim pengajar")
    m.p(
        "Setiap pengajar ditampilkan dalam kartu berisi inisial nama, nama lengkap, dan jabatan. "
        "Inisial dibuat otomatis dari dua kata pertama nama. Jika jabatan belum diisi, bagian "
        "jabatan tidak ditampilkan sehingga kartu tetap bersih.",
        align="justify",
    )
    m.p(
        "Bila belum ada data pengajar, halaman menampilkan pesan “Data pengajar belum tersedia”. "
        "Pesan ini akan hilang setelah pengajar pertama ditambahkan melalui menu Profil di "
        "dashboard.",
        align="justify",
    )

    m.h2("6.3 Kelas dan jumlah santri")
    m.p(
        "Bagian “Kelas yang sedang berjalan” menampilkan daftar kelas terurut secara alami, "
        "sehingga Kelas 2 berada setelah Kelas 1 dan bukan setelah Kelas 10. Setiap baris memuat "
        "nama kelas, keterangan, jumlah santri, dan garis proporsi yang menunjukkan perbandingan "
        "jumlah santri antarkelas.",
        align="justify",
    )
    m.figure(
        "12-profil-kelas.jpg",
        "Daftar kelas beserta keterangan, jumlah santri, dan garis proporsi.",
        width=16.0,
    )
    m.p(
        "Garis proporsi dihitung terhadap kelas dengan santri terbanyak. Kelas yang belum memiliki "
        "santri tetap tampil dengan garis pendek. Data ini membantu pengurus melihat sebaran "
        "santri secara cepat tanpa membuka dashboard.",
        align="justify",
    )

    m.h2("6.4 Ajakan bergabung")
    m.p(
        "Di akhir halaman terdapat kotak “Ingin bergabung dengan kelas kami?” dengan tombol "
        "“Info pendaftaran” yang menuju bagian pendaftaran di halaman Informasi. Tombol ini "
        "melengkapi perjalanan pengunjung: mengenal pengajar, melihat kelas, lalu mendaftar.",
        align="justify",
    )
    m.figure(
        "13-profil-cta.jpg",
        "Ajakan bergabung dengan tombol menuju informasi pendaftaran.",
        width=16.0,
    )

    m.h2("6.5 Tampilan di ponsel")
    m.p(
        "Aplikasi menyesuaikan tata letak berdasarkan lebar layar. Pada ponsel, navigasi berubah "
        "menjadi menu lipat, grid dokumentasi menjadi satu kolom, dan kartu pengajar tersusun "
        "vertikal. Tombol dan kolom input diperbesar agar mudah disentuh.",
        align="justify",
    )
    m.table(
        ["Elemen", "Desktop", "Ponsel"],
        [
            ["Navigasi", "Menu horizontal di header", "Tombol hamburger dan panel lipat"],
            ["Grid dokumentasi", "Dua kolom", "Satu kolom"],
            ["Kartu pengajar", "Dua sampai tiga kolom", "Satu kolom"],
            ["Tabel admin", "Tabel penuh dengan kolom Aksi", "Kartu ringkas per baris"],
            ["Tombol WhatsApp", "Kanan bawah", "Kanan bawah, ukuran tetap nyaman disentuh"],
        ],
        [3.8, 6.4, 6.2],
        caption="Perbedaan tata letak desktop dan ponsel.",
        size=8.6,
    )
    m.figure_pair(
        [
            ("36-mobile-beranda.jpg", "Beranda pada ponsel: sambutan, tombol, dan statistik tersusun vertikal.", "screens"),
            ("37-mobile-menu.jpg", "Menu navigasi ponsel yang terbuka dengan tautan Masuk dan Daftar.", "screens"),
        ],
        width_each=6.4,
    )
    m.figure_pair(
        [
            ("38-mobile-informasi.jpg", "Halaman Informasi pada ponsel dengan kartu dokumentasi satu kolom.", "screens"),
            ("39-mobile-profil.jpg", "Halaman Profil pada ponsel dengan kartu pengajar vertikal.", "screens"),
        ],
        width_each=6.4,
    )
    m.callout(
        "tip",
        "Uji sebelum membagikan tautan",
        "Buka website di ponsel sebelum membagikan tautan kepada orang tua. Periksa apakah foto "
        "terbaca jelas, tombol mudah disentuh, dan teks tidak terpotong.",
    )

    m.callout(
        "important",
        "Poin penting Bab 6",
        "Halaman Profil sepenuhnya dibentuk dari data pengajar, kelas, dan santri. Tampilan "
        "ponsel mengikuti lebar layar; tidak ada aplikasi terpisah yang perlu dipasang.",
    )

    # =====================================================================
    # BAB 7 — LOGIN
    # =====================================================================
    m.h1("Masuk ke Dashboard Admin", kicker="BAB 7")
    m.lead(
        "Dashboard hanya dapat dibuka oleh pengelola yang memiliki kredensial. Bab ini memandu "
        "proses masuk, menjelaskan pesan kesalahan, dan menunjukkan cara keluar dengan aman."
    )

    m.h2("7.1 Halaman masuk")
    m.p(
        "Halaman login dapat dibuka melalui tautan “Masuk” di header atau langsung ke /login. Di "
        "sisi kiri terdapat panel pengelola dengan foto dan statistik; di sisi kanan terdapat "
        "formulir username dan password. Pada layar kecil, panel kiri disembunyikan agar formulir "
        "lebih lega.",
        align="justify",
    )
    m.figure(
        "14-login-annot.jpg",
        "Halaman login dengan penanda kolom username, kolom password, tombol masuk, dan akun demo.",
        width=16.0,
    )
    m.ordered(
        [
            ("Kolom username. ", "Isi nama pengguna administrator."),
            ("Kolom password. ", "Isi kata sandi. Gunakan tombol Lihat untuk menampilkan sementara."),
            ("Tombol Masuk ke dashboard. ", "Memeriksa kredensial dan membuka dashboard."),
            ("Kotak akun demo. ", "Menampilkan contoh kredensial dan tombol Isi otomatis."),
        ]
    )

    m.h2("7.2 Langkah masuk")
    m.ordered(
        [
            "Buka /login melalui tautan Masuk pada header.",
            "Ketik username pada kolom pertama. Perhatikan huruf besar dan kecil.",
            "Ketik password pada kolom kedua. Tekan ikon mata atau tombol Lihat bila perlu memeriksa ejaan.",
            "Biarkan opsi “Ingat saya di perangkat ini” tercentang bila memakai perangkat pribadi.",
            "Tekan tombol Masuk ke dashboard.",
            "Tunggu hingga halaman Ringkasan terbuka. Anda siap bekerja.",
        ]
    )
    m.p(
        "Setelah berhasil masuk, aplikasi menyimpan penanda sesi di localStorage dengan kunci "
        "tpq-admin-auth. Selama penanda itu ada, membuka /admin/ringkasan tidak akan meminta "
        "login ulang. Keluar dari dashboard akan menghapus penanda tersebut.",
        align="justify",
    )

    m.h2("7.3 Jika kredensial salah")
    m.p(
        "Bila username atau password tidak cocok, aplikasi menampilkan kotak merah berisi pesan "
        "“Username atau password tidak sesuai. Coba lagi.” Periksa kembali ejaan, status Caps "
        "Lock, dan apakah akun pernah diubah melalui menu Akun.",
        align="justify",
    )
    m.figure(
        "15-login-error.jpg",
        "Pesan kesalahan ketika username atau password tidak cocok.",
        width=16.0,
    )
    m.table(
        ["Pesan atau keadaan", "Arti", "Tindakan"],
        [
            ["Username atau password tidak sesuai.", "Kredensial tidak cocok dengan data akun.", "Periksa ejaan, Caps Lock, dan kredensial terbaru."],
            ["Kolom tidak bisa dikirim", "Ada kolom wajib yang kosong.", "Isi username dan password."],
            ["Langsung masuk tanpa diminta", "Sesi sebelumnya masih aktif.", "Keluar melalui ikon logout bila memakai perangkat bersama."],
            ["Kembali ke halaman login", "Sesi berakhir atau penanda sesi dihapus.", "Masuk kembali dengan kredensial yang benar."],
        ],
        [5.2, 5.6, 5.6],
        caption="Pesan dan keadaan pada halaman login.",
        size=8.6,
    )

    m.h2("7.4 Akun demo dan isi otomatis")
    m.p(
        "Pada versi 1.0, akun awal adalah admin dengan password admin12345. Kotak “Akun demo” di "
        "bawah formulir menampilkan kredensial tersebut dan menyediakan tombol “Isi otomatis” "
        "untuk mengisi kedua kolom sekaligus. Fitur ini memudahkan pelatihan, tetapi jangan "
        "dibiarkan aktif pada website yang sudah dipublikasikan.",
        align="justify",
    )
    m.figure(
        "16-login-terisi.jpg",
        "Formulir login setelah tombol Isi otomatis dipakai.",
        width=16.0,
    )
    m.callout(
        "warn",
        "Ganti password awal",
        "Password admin12345 hanya untuk demonstrasi. Segera ganti melalui menu Akun sebelum "
        "website dipakai oleh pengurus. Gunakan kombinasi huruf dan angka yang tidak mudah "
        "ditebak.",
    )

    m.h2("7.5 Keluar dari dashboard")
    m.p(
        "Untuk keluar, buka dashboard lalu tekan ikon logout di kartu pengguna pada bagian bawah "
        "sidebar. Aplikasi akan menghapus penanda sesi dan mengembalikan Anda ke halaman "
        "beranda. Selalu keluar setelah memakai komputer bersama atau perangkat umum.",
        align="justify",
    )
    m.p(
        "Menutup tab atau peramban tidak selalu sama dengan keluar. Penanda sesi dapat tetap "
        "tersimpan, sehingga orang berikutnya yang membuka /admin/ringkasan masih dapat masuk. "
        "Gunakan tombol logout, bukan hanya menutup tab.",
        align="justify",
    )

    m.callout(
        "important",
        "Poin penting Bab 7",
        "Login memeriksa username dan password yang tersimpan di peramban. Sesi ditandai oleh "
        "tpq-admin-auth. Ganti password demo, gunakan logout, dan hindari memakai akun admin di "
        "perangkat bersama tanpa keluar.",
    )
