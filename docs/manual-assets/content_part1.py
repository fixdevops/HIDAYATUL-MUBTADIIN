"""Isi bab 1-7 Manual Book TPQ Hidayatul Mubtadiin."""

from build_manual_lib import CONTENT_W


def build_part1(m):
    # =====================================================================
    # BAB 1 — PENDAHULUAN
    # =====================================================================
    m.h1("Pendahuluan", kicker="BAB 1", page_break=False)
    m.lead(
        "Bab ini menjelaskan tujuan manual, siapa yang sebaiknya membacanya, apa saja yang "
        "tercakup, dan bagaimana manual ini disusun. Bacalah bagian ini terlebih dahulu agar "
        "pemakaian buku menjadi lebih terarah."
    )

    m.h2("1.1 Tujuan manual")
    m.p(
        "Manual Book ini disusun sebagai panduan resmi penggunaan Website dan Sistem Informasi "
        "TPQ Hidayatul Mubtadiin. Tujuannya adalah membantu pengurus, operator konten, dan "
        "pengelola data menjalankan website tanpa harus memahami kode program. Setiap pekerjaan "
        "utama—mengubah tampilan beranda, menambah dokumentasi kegiatan, memperbarui profil "
        "pengajar, mengelola santri, sampai mengganti akun administrator—dijelaskan langkah demi "
        "langkah disertai tangkapan layar.",
        align="justify",
    )
    m.p(
        "Setelah membaca manual ini, pembaca diharapkan mampu: (1) membuka dan menjelajahi "
        "halaman publik; (2) masuk ke dashboard admin dengan aman; (3) memperbarui konten dan "
        "data melalui formulir yang tersedia; serta (4) mengenali tanda-tanda masalah sederhana "
        "dan mengambil tindakan awal yang tepat.",
        align="justify",
    )

    m.h2("1.2 Sasaran pembaca")
    m.p(
        "Manual ini ditulis untuk beberapa peran yang berbeda. Tidak semua bab perlu dibaca oleh "
        "setiap orang; tabel berikut membantu memilih bagian yang paling relevan.",
        align="justify",
    )
    m.table(
        ["Peran", "Tanggung jawab utama", "Bab yang disarankan"],
        [
            [
                "Pengurus TPQ",
                "Menyetujui isi website, memantau kualitas informasi, dan memastikan data lembaga "
                "tetap akurat.",
                "Bab 1, 2, 4–6, 14",
            ],
            [
                "Operator konten",
                "Memperbarui beranda, dokumentasi kegiatan, dan informasi pendaftaran.",
                "Bab 1–10, 14",
            ],
            [
                "Admin data",
                "Mengelola data pengajar, kelas, dan santri serta menjaga kebersihan data.",
                "Bab 1–3, 7–8, 11–14",
            ],
            [
                "Pengelola akun",
                "Menjaga kredensial administrator dan menangani akses dashboard.",
                "Bab 1, 7, 8, 13, 14",
            ],
            [
                "Tim teknis / pengembang",
                "Menjalankan aplikasi, melakukan penyesuaian teknis, dan menyiapkan produksi.",
                "Seluruh bab, terutama Bab 3 dan 14",
            ],
        ],
        [3.4, 9.0, 4.0],
        caption="Peran pembaca dan bab yang disarankan.",
        size=8.7,
    )

    m.h2("1.3 Ruang lingkup")
    m.p(
        "Ruang lingkup manual dibatasi pada penggunaan aplikasi versi 1.0 yang saat ini "
        "berjalan. Hal-hal di luar batas tersebut tidak dibahas mendalam, tetapi disebutkan "
        "agar pembaca mengetahui batasannya.",
        align="justify",
    )
    m.table(
        ["Termasuk dalam manual", "Di luar manual ini"],
        [
            [
                "Halaman publik: Beranda, Informasi, dan Profil.",
                "Pembuatan server, basis data, dan konfigurasi jaringan produksi.",
            ],
            [
                "Login, logout, dan sesi administrator.",
                "Pendaftaran domain, sertifikat SSL, dan pengaturan hosting.",
            ],
            [
                "Pengelolaan beranda, kegiatan, pengaturan kontak, pengajar, kelas, santri, dan akun.",
                "Integrasi pembayaran, absensi, rapor digital, dan notifikasi otomatis.",
            ],
            [
                "Penyimpanan data di peramban (localStorage) beserta batasannya.",
                "Pengelolaan multi-pengguna dengan peran dan hak akses berbeda.",
            ],
            [
                "Penanganan masalah umum dan pertanyaan yang sering diajukan.",
                "Pemulihan data dari kerusakan perangkat keras atau bencana.",
            ],
        ],
        [8.3, 8.1],
        caption="Batas ruang lingkup manual.",
        size=8.7,
    )

    m.h2("1.4 Alur belajar yang disarankan")
    m.p(
        "Pembaca baru sebaiknya mengikuti urutan berikut. Urutan ini disusun dari pengenalan "
        "menuju praktik, sehingga setiap bab berdiri di atas pemahaman bab sebelumnya.",
        align="justify",
    )
    m.ordered(
        [
            ("Kenali sistemnya. ", "Baca Bab 2 untuk memahami hubungan halaman publik dan dashboard."),
            ("Buka aplikasinya. ", "Ikuti Bab 3 agar alamat dan cara menjalankan aplikasi tidak keliru."),
            ("Lihat sisi pengunjung. ", "Bab 4–6 menunjukkan tampilan yang dilihat masyarakat."),
            ("Masuk dengan aman. ", "Bab 7 menjelaskan login, pesan kesalahan, dan logout."),
            ("Pelajari dapur admin. ", "Bab 8 memperkenalkan navigasi dan pola kerja dashboard."),
            ("Praktikkan per menu. ", "Bab 9–13 memandu setiap pekerjaan pengelolaan."),
            ("Rawat dan cadangkan. ", "Bab 14 serta bagian Troubleshooting menjaga data tetap aman."),
        ]
    )

    m.h2("1.5 Konvensi penulisan")
    m.p(
        "Nama menu, tombol, dan kolom ditulis tebal agar mudah dicari. Teks yang diketik apa "
        "adanya—seperti alamat atau perintah—ditulis dengan huruf monospace. Langkah bernomor "
        "dikerjakan berurutan, sedangkan kotak berwarna memberikan penekanan tambahan.",
        align="justify",
    )
    m.p(
        "Tangkapan layar diambil pada aplikasi versi 1.0 dengan data contoh. Karena itu, angka "
        "seperti jumlah santri atau kegiatan dapat berbeda dengan data di perangkat Anda. "
        "Perbedaan angka adalah hal normal; yang perlu dicocokkan adalah nama menu, susunan "
        "kolom, dan alur langkahnya.",
        align="justify",
    )

    m.callout(
        "important",
        "Versi dan penyimpanan",
        "Aplikasi versi 1.0 menyimpan seluruh data di peramban (localStorage), bukan di server. "
        "Artinya, data hanya terlihat pada peramban dan perangkat yang sama. Bab 14 menjelaskan "
        "implikasi dan cara mencadangkan data.",
    )

    m.callout(
        "note",
        "Jika tampilan berbeda",
        "Pastikan Anda membuka aplikasi versi terbaru dan tidak sedang memakai mode penyamaran "
        "dengan data lama. Perbedaan kecil pada jarak, warna, atau ikon dapat terjadi karena "
        "peramban yang dipakai.",
    )

    # =====================================================================
    # BAB 2 — MENGENAL SISTEM & ARSITEKTUR
    # =====================================================================
    m.h1("Mengenal Sistem & Arsitektur Informasi", kicker="BAB 2")
    m.lead(
        "Website TPQ terdiri dari dua area yang bekerja bersama: halaman publik untuk pengunjung "
        "dan dashboard admin untuk pengelola. Bab ini memetakan keduanya beserta data yang "
        "menghubungkannya."
    )

    m.h2("2.1 Dua area dalam satu aplikasi")
    m.p(
        "Halaman publik dapat dibuka siapa saja tanpa login. Di sana pengunjung mengenal TPQ, "
        "melihat dokumentasi kegiatan, dan menemukan cara mendaftar. Dashboard admin hanya dapat "
        "dibuka setelah login dan dipakai untuk mengubah isi halaman publik serta mengelola data "
        "operasional. Perubahan yang disimpan di dashboard langsung memengaruhi halaman publik "
        "pada peramban yang sama.",
        align="justify",
    )
    m.figure(
        "sitemap.png",
        "Peta situs aplikasi: area publik di kiri dan dashboard admin di kanan.",
        subdir="figures",
    )
    m.table(
        ["Area", "Akses", "Halaman utama", "Fungsi"],
        [
            [
                "Publik",
                "Tanpa login",
                "Beranda, Informasi, Profil",
                "Memperkenalkan TPQ, menampilkan dokumentasi, membuka pendaftaran, dan menyediakan kontak.",
            ],
            [
                "Admin",
                "Perlu login",
                "Ringkasan, Beranda, Informasi, Profil, Data, Akun",
                "Mengubah konten, mengelola data pengajar/kelas/santri, dan merawat akun administrator.",
            ],
            [
                "Autentikasi",
                "Halaman masuk",
                "Login",
                "Memeriksa username dan password sebelum memberi akses ke dashboard.",
            ],
        ],
        [2.6, 2.6, 5.0, 6.2],
        caption="Perbandingan area publik dan area admin.",
        size=8.6,
    )

    m.h2("2.2 Halaman publik")
    m.p(
        "Ada tiga halaman publik yang saling terhubung melalui header dan footer. Semuanya "
        "memakai tata letak yang sama, sehingga pengunjung dapat berpindah dengan nyaman.",
        align="justify",
    )
    m.table(
        ["Rute", "Nama halaman", "Isi utama"],
        [
            ["/", "Beranda", "Sambutan, statistik santri/kelas/pengajar, tentang TPQ, program kelas, alur pendampingan, dokumentasi terbaru, dan ajakan mendaftar."],
            ["/informasi", "Informasi", "Galeri dokumentasi kegiatan dengan lightbox, informasi pendaftaran, kontak WhatsApp, dan alamat."],
            ["/profil", "Profil", "Tim pengajar, daftar kelas beserta jumlah santri, dan ajakan bergabung."],
        ],
        [2.4, 3.0, 11.0],
        caption="Tiga halaman publik beserta isinya.",
        size=8.7,
    )
    m.p(
        "Header memuat logo, menu Beranda–Informasi–Profil, tautan Kontak dan Masuk, serta tombol "
        "Daftar. Footer mengulang navigasi penting, menampilkan kontak sosial, peta lokasi, dan "
        "tombol kembali ke atas. Tombol WhatsApp mengambang selalu tersedia di kanan bawah "
        "apabila nomor WhatsApp telah diisi.",
        align="justify",
    )

    m.h2("2.3 Dashboard admin")
    m.p(
        "Dashboard admin dibagi menjadi dua kelompok menu. Kelompok Konten mengatur apa yang "
        "tampil di website, sedangkan kelompok Sistem mengatur data dan akun. Pembagian ini "
        "membantu pengelola menemukan pekerjaan dengan cepat.",
        align="justify",
    )
    m.table(
        ["Grup", "Menu", "Rute", "Pekerjaan utama"],
        [
            ["Konten", "Ringkasan", "/admin/ringkasan", "Melihat statistik, sebaran santri, kegiatan terbaru, dan pintasan."],
            ["Konten", "Beranda", "/admin/beranda", "Mengganti dua foto utama dan dua deskripsi beranda."],
            ["Konten", "Informasi", "/admin/informasi", "Mengelola kegiatan serta pengaturan pendaftaran, kontak, dan lokasi."],
            ["Konten", "Profil", "/admin/profil", "Mengelola pengajar dan kelas yang tampil di halaman profil."],
            ["Sistem", "Data", "/admin/data", "Melihat, mencari, menambah, mengubah, dan menghapus data pengajar serta santri."],
            ["Sistem", "Akun", "/admin/akun", "Mengganti username dan password administrator."],
        ],
        [2.2, 2.8, 4.2, 7.2],
        caption="Peta menu dashboard admin.",
        size=8.5,
    )
    m.p(
        "Formulir tambah dan edit memakai pola alamat yang sama, yaitu "
        "/admin/:jenis/create untuk data baru dan /admin/:jenis/:id/edit untuk data yang sudah "
        "ada. Parameter back menentukan halaman tujuan setelah tombol simpan atau batal ditekan, "
        "misalnya back=profil, back=data, atau back=informasi.",
        align="justify",
    )

    m.h2("2.4 Alur kerja pengelola")
    m.p(
        "Secara umum, pekerjaan pengelola berjalan dalam enam langkah: masuk, pilih menu, "
        "tambah atau ubah, simpan, lihat notifikasi, lalu periksa hasilnya di halaman publik. "
        "Alur ini berlaku untuk hampir semua menu sehingga mudah diingat.",
        align="justify",
    )
    m.figure(
        "workflow.png",
        "Alur kerja pengelola dari login sampai perubahan tampil di website.",
        subdir="figures",
    )
    m.ordered(
        [
            ("Masuk. ", "Buka /login, isi username dan password administrator."),
            ("Pilih menu. ", "Gunakan navigasi kiri sesuai pekerjaan yang akan dilakukan."),
            ("Tambah atau ubah. ", "Isi formulir, unggah foto, atau pilih baris data yang ingin diperbarui."),
            ("Simpan. ", "Tekan tombol simpan pada formulir. Data langsung tersimpan di peramban."),
            ("Perhatikan notifikasi. ", "Toast sukses muncul di kanan bawah sebagai konfirmasi."),
            ("Periksa hasil. ", "Buka halaman publik melalui tombol Lihat website untuk memastikan perubahan tampil."),
        ]
    )

    m.h2("2.5 Model data dan penyimpanan")
    m.p(
        "Seluruh data aplikasi disimpan sebagai satu objek JSON di localStorage dengan kunci "
        "tpq-data-v3. Objek tersebut memuat pengaturan situs, konten beranda, daftar pengajar, "
        "daftar kelas, daftar santri, daftar kegiatan, dan akun administrator. Kunci terpisah "
        "tpq-admin-auth hanya menyimpan penanda bahwa sesi admin sedang aktif.",
        align="justify",
    )
    m.figure(
        "datamodel.png",
        "Model data aplikasi: tujuh kelompok data dalam satu objek StoreData.",
        subdir="figures",
    )
    m.p(
        "Karena data berada di peramban, tidak ada proses unggah ke server. Foto yang dipilih "
        "dibaca di perangkat, diperkecil bila perlu, lalu disimpan sebagai data URL di dalam "
        "objek yang sama. Inilah sebabnya perubahan langsung terlihat tanpa menunggu proses "
        "build ulang.",
        align="justify",
    )

    m.h2("2.6 Teknologi dan dukungan peramban")
    m.table(
        ["Komponen", "Keterangan"],
        [
            ["Antarmuka", "React 19, TypeScript, Vite, dan Tailwind CSS v4."],
            ["Navigasi", "react-router-dom dengan rute publik, login, dan dashboard."],
            ["Animasi & ikon", "Motion untuk transisi, lucide-react untuk ikon."],
            ["Tipografi", "Fraunces dan Plus Jakarta Sans yang dimuat mandiri."],
            ["Penyimpanan", "localStorage peramban; tidak memerlukan basis data pada versi 1.0."],
            ["Peramban disarankan", "Chrome, Edge, Firefox, atau Safari versi terbaru. Chrome dipakai untuk tangkapan layar manual ini."],
        ],
        [4.0, 12.4],
        caption="Teknologi yang dipakai aplikasi versi 1.0.",
        size=8.7,
    )

    m.callout(
        "note",
        "Satu peramban, satu data",
        "Membuka aplikasi di peramban berbeda atau perangkat lain tidak otomatis menampilkan data "
        "yang sama. Data tidak disinkronkan karena belum ada server pusat.",
    )

    m.callout(
        "important",
        "Poin penting Bab 2",
        "Publik dan admin memakai aplikasi yang sama. Admin mengubah data di peramban; halaman "
        "publik membaca data yang sama. Tidak ada backend, sehingga sinkronisasi antarperangkat "
        "belum tersedia.",
    )

    # =====================================================================
    # BAB 3 — MENJALANKAN & MENGAKSES
    # =====================================================================
    m.h1("Menjalankan & Mengakses Website", kicker="BAB 3")
    m.lead(
        "Bab ini memandu cara menyiapkan perangkat, menjalankan aplikasi, dan membuka alamat yang "
        "benar. Bagian ini terutama berguna saat pertama kali memasang aplikasi atau ketika "
        "website perlu ditampilkan di komputer lain."
    )

    m.h2("3.1 Kebutuhan perangkat")
    m.p(
        "Aplikasi dapat dijalankan di komputer biasa tanpa server tambahan. Untuk penggunaan "
        "sehari-hari, peramban modern dan koneksi internet stabil sudah cukup. Koneksi internet "
        "diperlukan untuk memuat peta, membuka formulir pendaftaran eksternal, dan mengirim pesan "
        "WhatsApp.",
        align="justify",
    )
    m.table(
        ["Aspek", "Minimum", "Disarankan"],
        [
            ["Sistem operasi", "Windows 10, macOS 12, atau Linux modern", "Versi terbaru yang masih didukung"],
            ["Peramban", "Chrome/Edge/Firefox/Safari versi terbaru", "Chrome atau Edge desktop"],
            ["Layar", "Lebar 360 px (ponsel)", "Lebar 1366 px atau lebih untuk dashboard"],
            ["Memori", "4 GB RAM", "8 GB RAM atau lebih"],
            ["Penyimpanan", "Ruang kosong 500 MB untuk aplikasi dan foto", "1 GB atau lebih"],
            ["Jaringan", "Internet untuk peta dan tautan eksternal", "Internet stabil"],
        ],
        [3.2, 6.6, 6.6],
        caption="Kebutuhan perangkat minimum dan yang disarankan.",
        size=8.7,
    )

    m.h2("3.2 Menjalankan aplikasi di komputer")
    m.p(
        "Bagi tim teknis, aplikasi dijalankan melalui terminal pada folder proyek. Perintah "
        "berikut memasang dependensi sekali, lalu menjalankan server pengembangan. Alamat yang "
        "dipakai adalah http://127.0.0.1:5173.",
        align="justify",
    )
    m.code("npm install\nnpm run dev")
    m.p(
        "Setelah perintah dijalankan, terminal menampilkan alamat lokal. Buka alamat tersebut di "
        "peramban. Untuk membuat versi produksi, jalankan npm run build, lalu npm run preview "
        "untuk memeriksa hasil build sebelum dipasang di hosting.",
        align="justify",
    )
    m.table(
        ["Perintah", "Kegunaan", "Kapan dipakai"],
        [
            ["npm install", "Memasang seluruh dependensi proyek.", "Sekali setelah kode diperoleh atau dependensi berubah."],
            ["npm run dev", "Menjalankan server pengembangan dengan pembaruan otomatis.", "Saat menyunting atau mencoba aplikasi."],
            ["npm run build", "Membuat berkas produksi yang siap dipasang.", "Sebelum unggah ke hosting."],
            ["npm run preview", "Menjalankan hasil build secara lokal.", "Memeriksa hasil akhir sebelum rilis."],
        ],
        [3.8, 7.0, 5.6],
        caption="Perintah dasar menjalankan aplikasi.",
        size=8.7,
    )

    m.h2("3.3 Membuka aplikasi dari ponsel")
    m.p(
        "Untuk mencoba tampilan ponsel di jaringan lokal, server perlu dijalankan dengan akses "
        "jaringan, misalnya npm run dev -- --host. Setelah itu, buka alamat IP komputer di "
        "peramban ponsel, contohnya http://192.168.1.10:5173. Pastikan ponsel dan komputer berada "
        "pada jaringan Wi-Fi yang sama.",
        align="justify",
    )
    m.p(
        "Cara ini hanya untuk pengujian. Untuk penggunaan nyata di luar jaringan lokal, aplikasi "
        "perlu dipasang di hosting agar dapat diakses melalui domain resmi. Data yang dibuat di "
        "komputer tidak otomatis muncul di ponsel karena penyimpanan bersifat lokal.",
        align="justify",
    )

    m.h2("3.4 Alamat utama yang perlu diingat")
    m.table(
        ["Alamat", "Halaman", "Keterangan"],
        [
            ["/", "Beranda", "Titik awal untuk pengunjung."],
            ["/informasi", "Informasi", "Dokumentasi kegiatan dan pendaftaran."],
            ["/profil", "Profil", "Pengajar dan kelas."],
            ["/login", "Masuk admin", "Gerbang menuju dashboard."],
            ["/admin/ringkasan", "Ringkasan", "Halaman pertama setelah login."],
            ["/admin/beranda", "Beranda admin", "Mengubah foto dan deskripsi beranda."],
            ["/admin/informasi", "Informasi admin", "Mengelola kegiatan dan kontak."],
            ["/admin/profil", "Profil admin", "Mengelola pengajar dan kelas."],
            ["/admin/data", "Data", "Data lengkap pengajar dan santri."],
            ["/admin/akun", "Akun", "Mengganti kredensial administrator."],
        ],
        [4.6, 4.2, 7.6],
        caption="Alamat utama aplikasi.",
        size=8.6,
    )

    m.h2("3.5 Jika halaman tidak terbuka")
    m.p(
        "Apabila alamat tidak menampilkan apa pun, periksa hal-hal berikut secara berurutan. "
        "Sebagian besar masalah pembukaan halaman berasal dari server yang belum berjalan atau "
        "alamat yang salah ketik.",
        align="justify",
    )
    m.ordered(
        [
            "Pastikan terminal masih menjalankan server dan tidak menampilkan pesan kesalahan.",
            "Periksa alamat: gunakan http://127.0.0.1:5173, bukan alamat lain yang mungkin tersimpan di riwayat.",
            "Muat ulang halaman dengan Ctrl+F5 (Windows) atau Cmd+Shift+R (macOS).",
            "Coba peramban lain untuk memastikan masalah bukan pada cache peramban.",
            "Jika memakai jaringan lokal, pastikan ponsel dan komputer berada di Wi-Fi yang sama.",
            "Jika aplikasi sudah di hosting, hubungi penyedia hosting bila server tidak merespons.",
        ]
    )

    m.callout(
        "tip",
        "Simpan alamat sebagai bookmark",
        "Simpan /login dan /admin/ringkasan sebagai bookmark terpisah agar pengelola tidak perlu "
        "mengetik alamat setiap hari. Hindari membagikan bookmark dashboard kepada orang yang "
        "tidak berwenang.",
    )

    m.callout(
        "important",
        "Poin penting Bab 3",
        "Aplikasi berjalan di alamat lokal saat pengembangan. Tampilan ponsel dapat diuji melalui "
        "jaringan Wi-Fi, tetapi data tetap terpisah per peramban. Gunakan perintah build dan "
        "preview sebelum memasang ke hosting.",
    )
