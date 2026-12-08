"""Isi bab 8-14 Manual Book TPQ Hidayatul Mubtadiin."""


def build_part3(m):
    # =====================================================================
    # BAB 8 — DASHBOARD
    # =====================================================================
    m.h1("Mengenal Antarmuka Dashboard", kicker="BAB 8")
    m.lead(
        "Setelah login, pengelola bekerja di dalam dashboard. Bab ini memperkenalkan susunan "
        "layar, navigasi, pola tabel, dialog konfirmasi, dan notifikasi yang muncul di hampir "
        "semua menu."
    )

    m.h2("8.1 Tampilan ringkasan")
    m.p(
        "Halaman Ringkasan adalah titik awal setelah login. Di sini pengelola melihat sapaan, "
        "kartu statistik, sebaran santri per kelas, aksi cepat, kegiatan terbaru, dan tim "
        "pengajar. Gambar berikut menandai empat area utama.",
        align="justify",
    )
    m.figure(
        "17-admin-ringkasan.jpg",
        "Halaman Ringkasan dengan penanda navigasi admin, kartu sapaan, kartu statistik, dan sebaran santri.",
        width=16.0,
    )
    m.ordered(
        [
            ("Navigasi admin. ", "Sidebar berisi menu Konten dan Sistem serta kartu pengguna."),
            ("Kartu sapaan. ", "Menampilkan tanggal, salam, jumlah santri dan kelas, serta pintasan."),
            ("Kartu statistik. ", "Empat angka ringkas: pengajar, santri, kelas, dan kegiatan."),
            ("Sebaran santri. ", "Grafik batang jumlah santri untuk setiap kelas."),
        ]
    )

    m.h2("8.2 Sidebar dan menu")
    m.p(
        "Sidebar berada di sisi kiri pada layar lebar. Di bagian atas terdapat logo dan tulisan "
        "“Dashboard admin”; di tengah terdapat dua kelompok menu; di bagian bawah terdapat kartu "
        "pengguna dengan tombol logout. Pada layar kecil, sidebar berubah menjadi panel yang "
        "terbuka dari tombol hamburger.",
        align="justify",
    )
    m.figure(
        "34-sidebar.jpg",
        "Sidebar admin: logo, kelompok menu Konten dan Sistem, serta kartu pengguna dengan tombol logout.",
        width=5.4,
    )
    m.table(
        ["Elemen sidebar", "Fungsi", "Catatan"],
        [
            ["Logo dan nama", "Kembali ke Ringkasan.", "Dapat diklik."],
            ["Grup Konten", "Ringkasan, Beranda, Informasi, Profil.", "Mengatur isi website."],
            ["Grup Sistem", "Data dan Akun.", "Mengatur data operasional dan kredensial."],
            ["Menu aktif", "Ditandai latar hijau dan titik emas.", "Menunjukkan posisi halaman saat ini."],
            ["Kartu pengguna", "Menampilkan username dan peran Administrator.", "Tombol logout berada di kanan kartu."],
        ],
        [4.0, 7.4, 5.0],
        caption="Elemen pada sidebar dashboard.",
        size=8.6,
    )

    m.h2("8.3 Header atas")
    m.p(
        "Header tipis di bagian atas memuat jejak lokasi (Admin → nama halaman), tombol “Lihat "
        "website”, dan avatar pengguna. Tombol “Lihat website” membuka halaman publik di tab baru "
        "sehingga pengelola dapat memeriksa hasil pekerjaan tanpa kehilangan posisi di dashboard.",
        align="justify",
    )
    m.p(
        "Jejak lokasi membantu orientasi, terutama saat berada di formulir tambah atau edit. "
        "Pada halaman formulir, jejak akan menampilkan “Tambah data” atau “Edit data” sesuai "
        "konteks.",
        align="justify",
    )

    m.h2("8.4 Statistik dan sebaran santri")
    m.p(
        "Empat kartu statistik menghitung jumlah pengajar, santri, kelas, dan kegiatan secara "
        "otomatis. Angka akan berubah setelah data ditambah atau dihapus. Di bawahnya, grafik "
        "sebaran menampilkan jumlah santri per kelas dengan batang proporsional.",
        align="justify",
    )
    m.p(
        "Grafik ini berguna untuk memeriksa keseimbangan kelas. Jika satu kelas jauh lebih penuh "
        "daripada kelas lain, pengurus dapat mempertimbangkan pemindahan santri melalui menu "
        "Data. Batang minimum tetap terlihat meskipun kelas belum memiliki santri.",
        align="justify",
    )

    m.h2("8.5 Aksi cepat dan aktivitas terbaru")
    m.p(
        "Bagian bawah Ringkasan menyediakan pintasan pekerjaan yang sering dipakai: tambah "
        "pengajar, tambah santri, tambah kegiatan, dan perbarui akun. Di sampingnya terdapat "
        "daftar kegiatan terbaru dan tim pengajar. Setiap baris kegiatan memiliki tautan edit "
        "cepat.",
        align="justify",
    )
    m.figure(
        "18-admin-ringkasan-bawah.jpg",
        "Aksi cepat, kegiatan terbaru, dan tim pengajar di bagian bawah Ringkasan.",
        width=16.0,
    )
    m.p(
        "Aksi cepat tidak mengubah data secara langsung; ia hanya membuka formulir yang sesuai. "
        "Setelah formulir disimpan, Anda kembali ke halaman asal sesuai parameter back. Pola ini "
        "menghemat langkah dan mengurangi kesalahan navigasi.",
        align="justify",
    )

    m.h2("8.6 Pola tabel dan tombol aksi")
    m.p(
        "Hampir semua daftar data memakai pola tabel yang sama: kolom No, kolom data, dan kolom "
        "Aksi. Kolom Aksi berisi ikon pensil untuk mengedit dan ikon tempat sampah untuk "
        "menghapus. Pada layar kecil, tabel berubah menjadi kartu per baris dengan aksi yang "
        "sama.",
        align="justify",
    )
    m.figure(
        "35-tabel-aksi.jpg",
        "Potongan tabel data dengan kolom No, data, dan tombol edit serta hapus.",
        width=15.0,
    )
    m.table(
        ["Ikon / tombol", "Nama", "Hasil"],
        [
            ["Pensil", "Edit", "Membuka formulir edit untuk baris tersebut."],
            ["Tempat sampah", "Hapus", "Membuka dialog konfirmasi sebelum menghapus."],
            ["Batal", "Batal", "Menutup dialog atau membatalkan formulir tanpa menyimpan."],
            ["Simpan", "Simpan", "Menyimpan perubahan dan menampilkan notifikasi."],
        ],
        [3.6, 3.2, 9.6],
        caption="Tombol aksi yang sering muncul pada tabel dan formulir.",
        size=8.6,
    )

    m.h2("8.7 Dialog konfirmasi hapus")
    m.p(
        "Menghapus data tidak langsung dilakukan. Aplikasi menampilkan dialog dengan judul "
        "“Hapus <nama data>?” dan pesan bahwa data akan dihapus permanen dari daftar. Tekan "
        "Batal untuk membatalkan atau Hapus untuk melanjutkan. Dialog juga dapat ditutup dengan "
        "tombol silang, klik latar gelap, atau tombol Esc.",
        align="justify",
    )
    m.figure(
        "32-konfirmasi-hapus.jpg",
        "Dialog konfirmasi hapus data dengan tombol Batal dan Hapus.",
        width=14.0,
    )
    m.callout(
        "warn",
        "Penghapusan tidak dapat dibatalkan",
        "Tidak ada fitur undo pada versi 1.0. Pastikan data yang dipilih benar sebelum menekan "
        "Hapus. Cadangkan data terlebih dahulu bila ragu.",
    )

    m.h2("8.8 Notifikasi keberhasilan")
    m.p(
        "Setelah penyimpanan berhasil, muncul kartu notifikasi di kanan bawah dengan ikon centang "
        "hijau dan pesan seperti “Beranda berhasil disimpan.” Notifikasi hilang sendiri setelah "
        "sekitar 4,6 detik atau dapat ditutup dengan tombol silang.",
        align="justify",
    )
    m.figure(
        "33-notifikasi-sukses.jpg",
        "Notifikasi keberhasilan di kanan bawah setelah pengaturan disimpan.",
        width=14.0,
    )
    m.p(
        "Jika notifikasi tidak muncul, periksa apakah tombol simpan benar-benar ditekan dan tidak "
        "ada pesan kesalahan pada formulir. Notifikasi bukan satu-satunya bukti; selalu periksa "
        "hasilnya di halaman publik.",
        align="justify",
    )

    m.callout(
        "tip",
        "Buka dua tab",
        "Buka dashboard di satu tab dan halaman publik di tab lain. Setelah menyimpan, muat ulang "
        "tab publik untuk melihat perubahan secara langsung.",
    )

    m.callout(
        "important",
        "Poin penting Bab 8",
        "Sidebar mengatur navigasi, header menyediakan jalan cepat ke website, dan tabel memakai "
        "pola aksi yang konsisten. Setiap penghapusan melewati dialog konfirmasi dan setiap "
        "penyimpanan memberi notifikasi.",
    )

    # =====================================================================
    # BAB 9 — BERANDA ADMIN
    # =====================================================================
    m.h1("Mengelola Konten Beranda", kicker="BAB 9")
    m.lead(
        "Menu Beranda mengatur dua bagian utama halaman depan: foto dan deskripsi sambutan, serta "
        "foto dan penjelasan “Tentang kami”. Perubahan di sini langsung memengaruhi kesan pertama "
        "pengunjung."
    )

    m.h2("9.1 Membuka menu Beranda")
    m.p(
        "Dari sidebar, pilih Konten → Beranda. Halaman menampilkan dua kartu bernomor 01 dan 02, "
        "masing-masing dengan area unggah foto, kolom deskripsi, dan keterangan singkat. Tombol "
        "“Lihat beranda” di kanan atas membuka halaman publik di tab baru.",
        align="justify",
    )
    m.figure(
        "19-admin-beranda.jpg",
        "Halaman Beranda admin dengan dua kartu pengaturan foto dan deskripsi.",
        width=16.0,
    )
    m.p(
        "Kartu 01 mengatur bagian utama yang tampil paling atas, di samping sambutan dan "
        "statistik. Kartu 02 mengatur blok “Tentang kami” bersama foto pendukung. Keduanya "
        "memakai pola yang sama sehingga mudah dipelajari sekali dan dipakai berulang.",
        align="justify",
    )

    m.h2("9.2 Mengubah foto dan deskripsi")
    m.p(
        "Gambar berikut menandai tiga elemen penting pada kartu pengaturan. Angka merah pada "
        "gambar merujuk pada daftar di bawahnya.",
        align="justify",
    )
    m.figure(
        "20-admin-beranda-annot.jpg",
        "Kartu Beranda admin dengan penanda area unggah foto, kolom deskripsi, dan tombol simpan.",
        width=16.0,
    )
    m.ordered(
        [
            ("Area unggah foto. ", "Klik untuk memilih foto dari perangkat. Setelah terpasang, klik pratinjau untuk mengganti atau tombol × untuk menghapus."),
            ("Kolom deskripsi. ", "Tulis 2–4 kalimat yang hangat dan mudah dibaca. Hindari paragraf terlalu panjang."),
            ("Tombol simpan. ", "Menyimpan seluruh perubahan pada kedua kartu sekaligus."),
        ]
    )

    m.h2("9.3 Cara kerja unggah foto")
    m.p(
        "Saat memilih foto, aplikasi membaca berkas di perangkat lalu memperkecilnya bila perlu. "
        "Sisi terpanjang dibatasi 1400 piksel dan hasilnya disimpan sebagai JPEG dengan kualitas "
        "0,84 bila ukuran berkas melebihi 350 KB atau dimensinya terlalu besar. Karena itu, foto "
        "dari ponsel biasanya otomatis dikecilkan tanpa langkah tambahan.",
        align="justify",
    )
    m.table(
        ["Keadaan", "Tampilan", "Tindakan"],
        [
            ["Belum ada foto", "Kotak putus-putus dengan tombol Pilih foto.", "Klik dan pilih berkas gambar."],
            ["Foto terpasang", "Pratinjau dengan tulisan “Klik untuk mengganti”.", "Klik pratinjau untuk mengganti."],
            ["Ingin menghapus", "Tombol × di kanan atas pratinjau.", "Klik × lalu simpan perubahan."],
            ["Sedang memuat", "Ikon pemutar berputar.", "Tunggu hingga pratinjau muncul."],
        ],
        [3.8, 7.2, 5.4],
        caption="Keadaan area unggah foto.",
        size=8.6,
    )
    m.callout(
        "tip",
        "Pilih foto yang tepat",
        "Gunakan foto lanskap beresolusi cukup, dengan pencahayaan terang dan subjek utama di "
        "tengah. Hindari foto yang terlalu gelap atau banyak teks kecil karena akan terpotong "
        "pada layar ponsel.",
    )

    m.h2("9.4 Menulis deskripsi")
    m.p(
        "Deskripsi pertama tampil di bawah judul besar pada bagian sambutan. Deskripsi kedua "
        "tampil pada blok “Tentang kami”. Keduanya menerima beberapa baris teks dan mendukung "
        "pemisahan paragraf. Gunakan bahasa yang tenang, konkret, dan sesuai kondisi TPQ.",
        align="justify",
    )
    m.bullets(
        [
            ("Kalimat pembuka yang hangat. ", "Sebutkan siapa yang dibimbing dan suasana belajarnya."),
            ("Penjelasan singkat pendekatan. ", "Misalnya bimbingan bertahap, kelas kecil, atau pembiasaan adab."),
            ("Penutup yang mengundang. ", "Ajak orang tua mengenal TPQ atau menghubungi pengelola."),
        ]
    )
    m.p(
        "Hindari menulis janji yang tidak dapat dipenuhi, jadwal yang belum pasti, atau klaim "
        "prestasi tanpa dasar. Semua teks yang tampil di website sebaiknya melalui persetujuan "
        "pengurus.",
        align="justify",
    )

    m.h2("9.5 Menyimpan dan memeriksa hasil")
    m.p(
        "Tombol “Simpan beranda” berada pada bilah melayang di bawah layar. Bilah ini juga "
        "menampilkan status “Ada perubahan belum disimpan” atau “Semua perubahan tersimpan”. "
        "Tombol simpan tidak aktif bila tidak ada perubahan, sehingga tidak ada penyimpanan yang "
        "sia-sia.",
        align="justify",
    )
    m.p(
        "Setelah menekan simpan, tunggu notifikasi “Beranda berhasil disimpan.” Kemudian buka "
        "halaman publik dan muat ulang untuk memastikan foto serta teks sudah berubah. Bila belum "
        "berubah, periksa apakah Anda melihat tab peramban yang sama.",
        align="justify",
    )
    m.table(
        ["Kolom", "Nama data", "Kegunaan", "Saran"],
        [
            ["Foto bagian utama", "home.foto_1", "Latar bagian sambutan.", "Lanskap 16:10, subjek jelas, terang."],
            ["Deskripsi utama", "home.deskripsi_1", "Teks di bawah judul sambutan.", "2–4 kalimat, 240–420 karakter."],
            ["Foto bagian kedua", "home.foto_2", "Foto pendukung blok Tentang kami.", "Potret atau lanskap 4:5."],
            ["Deskripsi kedua", "home.deskripsi_2", "Penjelasan pendekatan TPQ.", "2–4 kalimat, bahasa hangat."],
        ],
        [3.6, 3.8, 5.0, 4.0],
        caption="Kolom pada menu Beranda.",
        size=8.5,
    )
    m.callout(
        "important",
        "Judul besar tidak diubah di sini",
        "Menu Beranda hanya mengubah foto dan dua deskripsi. Judul “Tumbuh dekat Al-Qur'an, dengan "
        "tenang.” serta label kecil di atasnya merupakan bagian kode. Perubahan judul memerlukan "
        "bantuan tim teknis.",
    )

    m.callout(
        "important",
        "Poin penting Bab 9",
        "Kedua kartu disimpan bersama. Foto otomatis dikompres, deskripsi sebaiknya ringkas, dan "
        "tombol simpan baru aktif setelah ada perubahan. Periksa hasil di tab publik.",
    )

    # =====================================================================
    # BAB 10 — INFORMASI ADMIN
    # =====================================================================
    m.h1("Mengelola Informasi & Kontak", kicker="BAB 10")
    m.lead(
        "Menu Informasi menggabungkan dua pekerjaan: mengelola dokumentasi kegiatan dan mengatur "
        "informasi pendaftaran, kontak, serta lokasi. Keduanya tampil di halaman Informasi dan "
        "beberapa bagian halaman lain."
    )

    m.h2("10.1 Gambaran halaman")
    m.p(
        "Halaman Informasi admin dibuka dengan tombol “Tambah kegiatan” dan tabel dokumentasi. Di "
        "bawahnya terdapat formulir “Pendaftaran & kontak” yang selalu terlihat. Tombol “Lihat "
        "hasilnya” membuka halaman Informasi publik di tab baru.",
        align="justify",
    )
    m.figure(
        "21-admin-informasi.jpg",
        "Halaman Informasi admin: tabel dokumentasi kegiatan dan formulir pengaturan kontak.",
        width=16.0,
    )
    m.p(
        "Tabel kegiatan menampilkan thumbnail foto, judul, dan deskripsi. Bila foto belum ada, "
        "muncul kotak pengganti dengan ikon gambar. Setiap baris memiliki tombol edit dan hapus "
        "seperti pada tabel lain.",
        align="justify",
    )

    m.h2("10.2 Menambah kegiatan")
    m.p(
        "Tekan tombol “Tambah kegiatan” untuk membuka formulir. Formulir memuat judul, deskripsi, "
        "dan unggahan foto. Judul wajib diisi; kolom lain opsional. Gambar berikut menandai empat "
        "elemen utama formulir.",
        align="justify",
    )
    m.figure(
        "23-admin-kegiatan-form.jpg",
        "Formulir tambah kegiatan dengan penanda judul, deskripsi, unggah foto, dan tombol simpan.",
        width=16.0,
    )
    m.ordered(
        [
            ("Judul kegiatan. ", "Tulis judul singkat yang menggambarkan momen, misalnya “Peringatan Maulid Nabi”."),
            ("Deskripsi. ", "Jelaskan siapa yang terlibat dan apa yang terjadi dalam 1–3 kalimat."),
            ("Unggah foto. ", "Pilih foto JPG atau PNG. Foto otomatis dioptimalkan."),
            ("Tombol simpan. ", "Menyimpan kegiatan dan kembali ke halaman Informasi admin."),
        ]
    )
    m.p(
        "Jika judul kosong lalu tombol simpan ditekan, aplikasi menampilkan pesan “Judul kegiatan "
        "wajib diisi.” Formulir tidak dikirim sampai kolom tersebut diisi. Pesan kesalahan muncul "
        "di dalam kartu formulir, tepat di atas tombol simpan.",
        align="justify",
    )

    m.h2("10.3 Mengedit kegiatan")
    m.p(
        "Klik ikon pensil pada baris kegiatan untuk membuka formulir edit. Semua nilai yang sudah "
        "tersimpan dimuat ke dalam formulir, termasuk foto. Ubah bagian yang perlu, lalu tekan "
        "“Simpan perubahan”. Tombol “Batal” atau “Kembali” membawa Anda ke halaman Informasi "
        "tanpa menyimpan.",
        align="justify",
    )
    m.figure(
        "24-admin-kegiatan-edit.jpg",
        "Formulir edit kegiatan dengan data yang sudah terisi.",
        width=16.0,
    )
    m.p(
        "Judul formulir berubah menjadi “Edit kegiatan” dan keterangan di bawahnya menampilkan ID "
        "data, misalnya “ID #1”. ID berguna saat tim teknis memeriksa data, tetapi tidak perlu "
        "diingat oleh pengelola sehari-hari.",
        align="justify",
    )

    m.h2("10.4 Pengaturan pendaftaran dan kontak")
    m.p(
        "Formulir di bagian bawah mengatur tautan pendaftaran, nomor WhatsApp, akun sosial, peta, "
        "dan alamat. Perubahan disimpan dengan tombol “Simpan pengaturan” dan langsung memengaruhi "
        "halaman publik, footer, serta tombol WhatsApp mengambang.",
        align="justify",
    )
    m.figure(
        "22-admin-informasi-pengaturan.jpg",
        "Formulir Pendaftaran & kontak dengan kolom tautan, WhatsApp, sosial, peta, dan alamat.",
        width=16.0,
    )
    m.table(
        ["Kolom", "Isi yang diharapkan", "Tampil di"],
        [
            ["Link pendaftaran", "Alamat Google Form atau halaman pendaftaran.", "Tombol Daftar di beranda dan kartu formulir di halaman Informasi."],
            ["Nomor WhatsApp", "Nomor Indonesia, misalnya 0812xxxxxxx.", "Tombol WhatsApp mengambang, footer, dan kartu kontak."],
            ["Instagram", "Nama akun atau alamat lengkap Instagram.", "Footer bagian Terhubung."],
            ["Facebook", "Nama halaman atau alamat lengkap Facebook.", "Footer bagian Terhubung."],
            ["Link Google Maps", "Alamat peta lokasi TPQ.", "Tautan “Buka di Google Maps” di footer."],
            ["Alamat", "Alamat lengkap TPQ.", "Footer dan bagian pendaftaran di halaman Informasi."],
        ],
        [3.6, 7.0, 5.8],
        caption="Kolom pada pengaturan pendaftaran dan kontak.",
        size=8.4,
    )

    m.h2("10.5 Format tautan yang benar")
    m.p(
        "Nomor WhatsApp tidak harus ditulis dengan kode negara. Aplikasi mengambil angka saja, "
        "lalu mengubah awalan 0 menjadi 62. Nomor 0812xxxxxxx akan menjadi tautan "
        "https://wa.me/62812xxxxxxx. Karena itu, hindari menulis nomor dengan spasi atau tanda "
        "baca berlebihan; angka saja sudah cukup.",
        align="justify",
    )
    m.p(
        "Untuk Instagram dan Facebook, Anda dapat mengisi nama akun atau alamat lengkap. Bila "
        "alamat lengkap diawali http:// atau https://, tautan dipakai apa adanya. Bila hanya nama, "
        "aplikasi membuat tautan pencarian ke platform tersebut. Untuk hasil terbaik, gunakan "
        "alamat lengkap.",
        align="justify",
    )
    m.table(
        ["Jenis", "Contoh isian", "Hasil"],
        [
            ["WhatsApp", "081234567890", "https://wa.me/6281234567890"],
            ["WhatsApp", "6281234567890", "https://wa.me/6281234567890"],
            ["Pendaftaran", "https://forms.gle/abc123", "Tombol membuka formulir di tab baru."],
            ["Instagram", "https://instagram.com/tpq.hidayatulmubtadiin", "Tautan langsung ke profil."],
            ["Instagram", "@tpq.hidayatulmubtadiin", "Tautan pencarian Instagram."],
            ["Maps", "https://maps.google.com/?q=Tlogohaji+Sumberrejo", "Tautan peta lokasi."],
        ],
        [3.2, 7.4, 5.8],
        caption="Contoh isian tautan dan hasilnya.",
        size=8.5,
    )

    m.callout(
        "warn",
        "Ganti data contoh",
        "Data awal memuat nomor WhatsApp 0895xxxxxxxx dan tautan forms.gle/ganti-link-ini. Keduanya "
        "adalah contoh. Ganti dengan nomor dan formulir yang benar sebelum website dibagikan.",
    )

    m.callout(
        "important",
        "Poin penting Bab 10",
        "Kegiatan dikelola melalui tabel dan formulir; kontak dikelola melalui satu formulir. "
        "Judul kegiatan wajib diisi. Nomor WhatsApp otomatis dinormalisasi, dan tautan kosong "
        "membuat tombol terkait tidak tampil.",
    )

    # =====================================================================
    # BAB 11 — PROFIL ADMIN
    # =====================================================================
    m.h1("Mengelola Profil: Pengajar & Kelas", kicker="BAB 11")
    m.lead(
        "Menu Profil mengatur dua kelompok data yang tampil di halaman Profil publik: tim pengajar "
        "dan daftar kelas. Keduanya juga memengaruhi statistik di beranda dan sebaran santri di "
        "dashboard."
    )

    m.h2("11.1 Gambaran halaman")
    m.p(
        "Halaman Profil admin dibuka dengan tiga kartu statistik: pengajar, kelas, dan santri. "
        "Kartu pengajar dan kelas dapat diklik untuk menggulir ke bagian terkait; kartu santri "
        "mengarah ke menu Data. Di bawahnya terdapat dua bagian, yaitu Pengajar dan Kelas.",
        align="justify",
    )
    m.figure(
        "25-admin-profil.jpg",
        "Halaman Profil admin dengan kartu statistik, tabel pengajar, dan tabel kelas.",
        width=16.0,
    )
    m.p(
        "Masing-masing bagian memiliki tombol tambah sendiri. Tombol “Tambah pengajar” berwarna "
        "utama, sedangkan “Tambah kelas” berwarna lebih lembut. Perbedaan warna membantu "
        "membedakan aksi, tetapi keduanya bekerja dengan pola yang sama.",
        align="justify",
    )

    m.h2("11.2 Mengelola pengajar")
    m.p(
        "Tabel pengajar menampilkan nama dan jabatan. Untuk menambah, tekan “Tambah pengajar” dan "
        "isi formulir. Nama lengkap wajib diisi; jabatan, tempat/tanggal lahir, dan alamat "
        "opsional. Data tempat lahir dan alamat tidak tampil di halaman publik, tetapi tersedia "
        "di menu Data untuk keperluan administrasi.",
        align="justify",
    )
    m.figure(
        "27-admin-pengajar-form.jpg",
        "Formulir tambah pengajar dengan kolom nama, jabatan, tempat/tanggal lahir, dan alamat.",
        width=16.0,
    )
    m.table(
        ["Kolom", "Wajib", "Jenis", "Keterangan"],
        [
            ["Nama lengkap", "Ya", "Teks", "Nama yang tampil di kartu pengajar."],
            ["Jabatan", "Tidak", "Teks", "Misalnya Ustadz atau Ustadzah."],
            ["Tempat, tanggal lahir", "Tidak", "Teks", "Disimpan untuk administrasi, tidak tampil di profil publik."],
            ["Alamat", "Tidak", "Teks panjang", "Disimpan untuk administrasi."],
        ],
        [4.2, 1.6, 3.2, 7.4],
        caption="Kolom formulir pengajar.",
        size=8.6,
    )
    m.p(
        "Setelah disimpan, pengajar muncul di halaman Profil publik pada urutan data. Inisial "
        "nama dibuat otomatis dari dua kata pertama. Bila jabatan kosong, baris jabatan tidak "
        "ditampilkan sehingga kartu tetap rapi.",
        align="justify",
    )

    m.h2("11.3 Mengelola kelas")
    m.p(
        "Tabel kelas menampilkan nama kelas dan keterangan. Tekan “Tambah kelas” untuk membuka "
        "formulir. Nama kelas wajib diisi, sedangkan keterangan opsional. Keterangan sebaiknya "
        "menjelaskan materi atau tingkat, misalnya “Iqra 1–2 dengan pembiasaan membaca harian”.",
        align="justify",
    )
    m.figure(
        "26-admin-profil-kelas.jpg",
        "Bagian kelas pada halaman Profil admin dengan tombol tambah kelas.",
        width=16.0,
    )
    m.table(
        ["Kolom", "Wajib", "Jenis", "Keterangan"],
        [
            ["Nama kelas", "Ya", "Teks", "Misalnya Kelas 1 atau Kelas Tahfiz."],
            ["Keterangan", "Tidak", "Teks", "Materi atau catatan singkat yang tampil di halaman publik."],
        ],
        [3.8, 1.6, 3.0, 8.0],
        caption="Kolom formulir kelas.",
        size=8.6,
    )
    m.p(
        "Nama kelas sebaiknya konsisten dan mudah diurutkan, misalnya “Kelas 1” sampai “Kelas 6”. "
        "Halaman publik mengurutkan kelas secara alami, sehingga angka 2 berada setelah angka 1. "
        "Nama yang terlalu kreatif dapat menyulitkan pengurutan dan pencarian.",
        align="justify",
    )

    m.h2("11.4 Dampak perubahan ke halaman publik")
    m.p(
        "Perubahan pada pengajar dan kelas langsung terlihat di halaman Profil setelah halaman "
        "dimuat ulang. Jumlah pengajar, kelas, dan santri pada chip serta statistik beranda ikut "
        "berubah. Keterangan kelas juga muncul di daftar program pada beranda.",
        align="justify",
    )
    m.p(
        "Menghapus pengajar hanya menghapus data pengajar tersebut. Menghapus kelas memiliki "
        "dampak tambahan: semua santri yang berada di kelas itu menjadi “Tanpa kelas”. Santri "
        "tidak ikut terhapus, tetapi kehilangan relasi kelas sampai Anda menetapkannya kembali.",
        align="justify",
    )
    m.table(
        ["Tindakan", "Dampak pada pengajar", "Dampak pada kelas", "Dampak pada santri"],
        [
            ["Tambah pengajar", "Baris baru muncul.", "Tidak berubah.", "Tidak berubah."],
            ["Edit pengajar", "Nama/jabatan diperbarui.", "Tidak berubah.", "Tidak berubah."],
            ["Hapus pengajar", "Baris dihapus permanen.", "Tidak berubah.", "Tidak berubah."],
            ["Tambah kelas", "Tidak berubah.", "Baris baru muncul.", "Belum terhubung sampai dipilih."],
            ["Hapus kelas", "Tidak berubah.", "Baris dihapus permanen.", "Santri di kelas itu menjadi Tanpa kelas."],
        ],
        [3.2, 4.2, 4.2, 4.8],
        caption="Dampak tindakan pada data pengajar, kelas, dan santri.",
        size=8.4,
    )

    m.callout(
        "warn",
        "Hapus kelas dengan hati-hati",
        "Sebelum menghapus kelas, pindahkan santrinya ke kelas lain melalui menu Data. Setelah "
        "kelas dihapus, relasi santri tidak dapat dipulihkan otomatis.",
    )

    m.callout(
        "important",
        "Poin penting Bab 11",
        "Pengajar dan kelas dikelola dari menu Profil. Nama wajib diisi. Data pengajar yang detail "
        "tersedia di menu Data, sedangkan kelas yang dihapus membuat santrinya menjadi tanpa "
        "kelas.",
    )

    # =====================================================================
    # BAB 12 — DATA SANTRI
    # =====================================================================
    m.h1("Mengelola Data Santri", kicker="BAB 12")
    m.lead(
        "Menu Data adalah pusat administrasi pengajar dan santri. Di sini pengelola dapat mencari "
        "nama, menambah santri, memilih kelas, memperbarui data, dan menghapus baris yang sudah "
        "tidak diperlukan."
    )

    m.h2("12.1 Gambaran halaman Data")
    m.p(
        "Halaman Data menampilkan kotak pencarian di atas, diikuti tabel Pengajar dan tabel "
        "Santri. Tabel pengajar memuat nama, tempat/tanggal lahir, dan alamat. Tabel santri "
        "memuat nama, tempat/tanggal lahir, alamat, dan kelas.",
        align="justify",
    )
    m.figure(
        "28-admin-data.jpg",
        "Halaman Data dengan kotak pencarian, tabel pengajar, dan tabel santri.",
        width=16.0,
    )
    m.p(
        "Tombol “Tambah santri” di kanan atas membuka formulir santri baru. Tombol “Tambah” yang "
        "lebih kecil juga tersedia pada masing-masing bagian. Keduanya mengarah ke formulir yang "
        "sama dengan parameter kembali ke menu Data.",
        align="justify",
    )

    m.h2("12.2 Mencari data")
    m.p(
        "Ketik nama pada kotak “Cari nama pengajar atau santri…”. Daftar menyaring segera tanpa "
        "menekan tombol. Pencarian tidak membedakan huruf besar dan kecil, dan hanya memeriksa "
        "kolom nama. Tombol × di kanan kotak menghapus kata kunci dan menampilkan seluruh data.",
        align="justify",
    )
    m.figure(
        "29-admin-data-cari.jpg",
        "Pencarian data dengan penanda kolom pencarian dan jumlah hasil.",
        width=16.0,
    )
    m.ordered(
        [
            ("Kolom pencarian. ", "Tempat mengetik nama pengajar atau santri."),
            ("Jumlah hasil. ", "Chip menunjukkan berapa pengajar dan santri yang cocok dengan kata kunci."),
        ]
    )
    m.p(
        "Jika pencarian tidak menemukan hasil, tabel menampilkan pesan khusus, misalnya “Tidak ada "
        "santri dengan nama tersebut.” Pesan ini berbeda dari keadaan kosong biasa yang berarti "
        "belum ada data sama sekali.",
        align="justify",
    )

    m.h2("12.3 Menambah dan mengedit santri")
    m.p(
        "Formulir santri memuat nama lengkap, tempat/tanggal lahir, alamat, dan pilihan kelas. "
        "Nama wajib diisi. Pilihan kelas berisi daftar kelas yang tersedia ditambah opsi “Tanpa "
        "kelas”. Jika kelas belum ditentukan, santri tetap tersimpan dan dapat dipilihkan kelas "
        "kemudian.",
        align="justify",
    )
    m.figure(
        "30-admin-santri-form.jpg",
        "Formulir santri yang telah diisi dengan nama, tempat/tanggal lahir, alamat, dan kelas.",
        width=16.0,
    )
    m.table(
        ["Kolom", "Wajib", "Jenis", "Keterangan"],
        [
            ["Nama lengkap", "Ya", "Teks", "Nama santri yang tampil di tabel dan statistik."],
            ["Tempat, tanggal lahir", "Tidak", "Teks", "Contoh: Bojonegoro, 12 Maret 2016."],
            ["Alamat", "Tidak", "Teks panjang", "Desa dan kecamatan."],
            ["Kelas", "Tidak", "Pilihan", "Daftar kelas atau Tanpa kelas."],
        ],
        [4.2, 1.6, 3.0, 7.6],
        caption="Kolom formulir santri.",
        size=8.6,
    )
    m.p(
        "Saat mengedit, semua nilai dimuat ke formulir. Mengosongkan kolom opsional akan menyimpan "
        "nilai kosong, dan tabel menampilkan tulisan “belum diisi”. Untuk memindahkan santri ke "
        "kelas lain, cukup ubah pilihan kelas lalu simpan.",
        align="justify",
    )

    m.h2("12.4 Mengubah dan menghapus baris")
    m.p(
        "Setiap baris memiliki tombol pensil dan tempat sampah. Tombol pensil membuka formulir "
        "edit; tombol tempat sampah membuka dialog konfirmasi. Setelah dikonfirmasi, data dihapus "
        "permanen dan notifikasi “Santri berhasil dihapus.” muncul di kanan bawah.",
        align="justify",
    )
    m.p(
        "Penghapusan santri tidak memengaruhi data kelas. Sebaliknya, penghapusan kelas akan "
        "membuat santri di dalamnya menjadi tanpa kelas. Karena itu, urutan yang aman adalah "
        "memindahkan santri terlebih dahulu, baru menghapus kelas.",
        align="justify",
    )

    m.h2("12.5 Keadaan kosong dan pencarian kosong")
    m.p(
        "Bila belum ada santri, tabel menampilkan pesan “Belum ada data” beserta ajakan menekan "
        "tombol Tambah. Bila pencarian tidak menemukan nama, pesan yang muncul menyesuaikan kata "
        "kunci. Kedua keadaan ini membantu membedakan antara data yang memang belum ada dan data "
        "yang tidak cocok dengan pencarian.",
        align="justify",
    )

    m.callout(
        "tip",
        "Gunakan nama lengkap",
        "Simpan nama santri secara lengkap dan konsisten. Nama panggilan yang berbeda-beda "
        "menyulitkan pencarian dan pembuatan laporan orang tua.",
    )

    m.callout(
        "important",
        "Poin penting Bab 12",
        "Pencarian hanya memeriksa nama. Santri boleh tanpa kelas. Menghapus kelas membuat "
        "santrinya menjadi tanpa kelas, sedangkan menghapus santri tidak memengaruhi kelas.",
    )

    # =====================================================================
    # BAB 13 — AKUN
    # =====================================================================
    m.h1("Mengelola Akun & Keamanan", kicker="BAB 13")
    m.lead(
        "Menu Akun menjaga pintu masuk dashboard. Di sini administrator dapat mengganti username "
        "dan password. Perubahan berlaku untuk proses login berikutnya, sehingga penting dicatat "
        "dan disimpan di tempat yang aman."
    )

    m.h2("13.1 Halaman Akun")
    m.p(
        "Halaman Akun menampilkan kartu gelap “Akun saat ini” di sisi kiri dan formulir “Perbarui "
        "akun” di sisi kanan. Kartu kiri memperlihatkan inisial, username aktif, dan peran "
        "Administrator. Formulir kanan berisi dua kolom: username baru dan password baru.",
        align="justify",
    )
    m.figure(
        "31-admin-akun.jpg",
        "Halaman Akun dengan kartu akun saat ini dan formulir pembaruan kredensial.",
        width=16.0,
    )

    m.h2("13.2 Mengubah username")
    m.p(
        "Isi kolom “Username baru” dengan nama pengguna yang diinginkan, lalu tekan “Simpan akun”. "
        "Kosongkan kolom bila tidak ingin mengubah username. Username baru akan dipakai pada "
        "login berikutnya; sesi yang sedang aktif tidak terputus.",
        align="justify",
    )
    m.p(
        "Pilih username yang mudah diingat pengelola tetapi tidak mudah ditebak orang luar. "
        "Hindari memakai nama pribadi lengkap atau kata “admin” saja bila website sudah "
        "dipublikasikan. Catat perubahan di tempat yang aman.",
        align="justify",
    )

    m.h2("13.3 Mengubah password")
    m.p(
        "Isi kolom “Password baru” dengan minimal 6 karakter. Gunakan tombol Lihat untuk "
        "memeriksa ejaan sebelum menyimpan. Bila password kurang dari 6 karakter, aplikasi "
        "menampilkan pesan “Password minimal 6 karakter.” dan tidak menyimpan perubahan.",
        align="justify",
    )
    m.p(
        "Password yang kuat sebaiknya menggabungkan huruf besar, huruf kecil, angka, dan simbol. "
        "Hindari tanggal lahir, nama anak, atau urutan angka yang mudah ditebak. Ganti password "
        "secara berkala, terutama setelah perangkat dipakai orang lain.",
        align="justify",
    )

    m.h2("13.4 Aturan dan pesan kesalahan")
    m.table(
        ["Keadaan", "Pesan", "Tindakan"],
        [
            ["Kedua kolom kosong", "Isi username atau password baru terlebih dahulu.", "Isi salah satu kolom."],
            ["Password kurang dari 6 karakter", "Password minimal 6 karakter.", "Gunakan password yang lebih panjang."],
            ["Hanya username diisi", "Tidak ada kesalahan; username diperbarui.", "Periksa notifikasi dan login berikutnya."],
            ["Hanya password diisi", "Tidak ada kesalahan; password diperbarui.", "Periksa notifikasi dan login berikutnya."],
            ["Berhasil", "Akun berhasil diperbarui.", "Catat kredensial baru di tempat aman."],
        ],
        [5.4, 6.4, 4.6],
        caption="Aturan dan pesan pada menu Akun.",
        size=8.5,
    )
    m.callout(
        "warn",
        "Jangan sampai lupa",
        "Tidak ada fitur pemulihan password melalui surel pada versi 1.0. Jika kredensial hilang, "
        "satu-satunya jalan adalah mereset data peramban, yang juga menghapus seluruh data "
        "aplikasi. Catat kredensial baru segera setelah menggantinya.",
    )

    m.h2("13.5 Sesi dan logout")
    m.p(
        "Setelah login, sesi ditandai di localStorage. Mengganti username atau password tidak "
        "langsung mengakhiri sesi yang sedang berjalan, tetapi login berikutnya harus memakai "
        "kredensial baru. Untuk mengakhiri sesi, gunakan tombol logout di sidebar.",
        align="justify",
    )
    m.p(
        "Pada perangkat bersama, biasakan logout sebelum meninggalkan komputer. Menutup tab tidak "
        "cukup karena penanda sesi dapat tetap tersimpan. Jika perangkat akan dipinjamkan, "
        "pertimbangkan menghapus data situs setelah logout.",
        align="justify",
    )

    m.h2("13.6 Kebiasaan keamanan")
    m.bullets(
        [
            ("Ganti password demo. ", "Jangan pernah memakai admin12345 pada website yang sudah dipublikasikan."),
            ("Simpan di pengelola kata sandi. ", "Gunakan aplikasi pengelola kata sandi atau catatan aman."),
            ("Batasi akses. ", "Hanya orang yang berwenang mengetahui kredensial administrator."),
            ("Periksa perangkat. ", "Pastikan komputer bebas dari malware dan tidak memakai ekstensi mencurigakan."),
            ("Logout setelah selesai. ", "Terutama di komputer sekolah, warnet, atau perangkat bersama."),
        ]
    )

    m.callout(
        "important",
        "Poin penting Bab 13",
        "Username dan password diubah dari menu Akun. Password minimal 6 karakter. Perubahan "
        "berlaku pada login berikutnya, dan tidak ada pemulihan mandiri bila kredensial hilang.",
    )

    # =====================================================================
    # BAB 14 — PENYIMPANAN & PERAWATAN
    # =====================================================================
    m.h1("Penyimpanan Data & Perawatan", kicker="BAB 14")
    m.lead(
        "Memahami cara data disimpan adalah kunci merawat website. Bab ini menjelaskan localStorage, "
        "batasannya, cara mencadangkan data secara manual, dan rutinitas perawatan yang "
        "disarankan."
    )

    m.h2("14.1 Di mana data disimpan")
    m.p(
        "Aplikasi menyimpan seluruh data sebagai satu objek JSON di localStorage peramban. Kunci "
        "utama adalah tpq-data-v3. Objek ini memuat pengaturan, konten beranda, pengajar, kelas, "
        "santri, kegiatan, dan akun administrator. Penanda sesi disimpan terpisah pada kunci "
        "tpq-admin-auth.",
        align="justify",
    )
    m.table(
        ["Kunci localStorage", "Isi", "Kapan berubah"],
        [
            ["tpq-data-v3", "Seluruh data aplikasi dalam satu objek JSON.", "Setiap kali konten atau data disimpan, ditambah, diedit, atau dihapus."],
            ["tpq-admin-auth", "Penanda sesi bernilai “1” saat admin aktif.", "Saat login berhasil dan saat logout."],
        ],
        [4.4, 7.6, 4.4],
        caption="Kunci penyimpanan pada peramban.",
        size=8.6,
    )
    m.p(
        "Data ditulis otomatis setiap kali ada perubahan. Tidak ada tombol “unggah ke server” karena "
        "memang belum ada server. Inilah sebabnya perubahan terasa cepat, tetapi juga sebabnya "
        "data tidak berpindah antarperangkat.",
        align="justify",
    )

    m.h2("14.2 Batasan localStorage")
    m.table(
        ["Batasan", "Penjelasan", "Mitigasi"],
        [
            ["Terikat peramban", "Data di Chrome tidak terlihat di Firefox atau Edge.", "Gunakan satu peramban untuk pengelolaan."],
            ["Terikat perangkat", "Data di komputer tidak otomatis muncul di ponsel.", "Cadangkan dan pulihkan secara manual, atau sediakan backend."],
            ["Kuota terbatas", "Biasanya sekitar 5 MB per origin; foto base64 cepat memenuhi kuota.", "Gunakan foto secukupnya dan kompres sebelum diunggah."],
            ["Mode penyamaran", "Data hilang saat jendela penyamaran ditutup.", "Jangan mengelola data dari mode penyamaran."],
            ["Hapus data situs", "Menghapus cookie/data situs menghapus seluruh data.", "Cadangkan sebelum membersihkan peramban."],
            ["Tidak ada sinkronisasi", "Dua pengelola di perangkat berbeda memiliki data masing-masing.", "Tetapkan satu perangkat sebagai sumber resmi."],
        ],
        [3.6, 7.2, 5.6],
        caption="Batasan penyimpanan lokal dan cara mengurangi risikonya.",
        size=8.4,
    )
    m.p(
        "Bila kuota penuh, aplikasi tetap dapat menyimpan perubahan di memori selama halaman "
        "terbuka, tetapi data tersebut tidak bertahan setelah halaman dimuat ulang. Gejalanya "
        "adalah perubahan terlihat sesaat lalu kembali ke keadaan sebelumnya. Kurangi jumlah atau "
        "ukuran foto bila ini terjadi.",
        align="justify",
    )

    m.h2("14.3 Mencadangkan data secara manual")
    m.p(
        "Versi 1.0 belum menyediakan tombol ekspor. Untuk keperluan cadangan, tim teknis dapat "
        "menyalin nilai localStorage melalui Developer Tools. Langkah ini hanya disarankan untuk "
        "pengguna yang memahami konsekuensinya.",
        align="justify",
    )
    m.ordered(
        [
            "Buka aplikasi di peramban yang menyimpan data.",
            "Tekan F12 atau klik kanan lalu pilih Inspect untuk membuka Developer Tools.",
            "Buka tab Application (Chrome/Edge) atau Storage (Firefox), lalu pilih Local Storage.",
            "Pilih origin aplikasi, misalnya http://127.0.0.1:5173.",
            "Salin nilai tpq-data-v3, lalu simpan sebagai berkas teks atau dokumen.",
        ]
    )
    m.code("copy(localStorage.getItem('tpq-data-v3'))")
    m.p(
        "Perintah di atas menyalin seluruh data ke papan klip saat dijalankan di Console. Tempel "
        "hasilnya ke berkas teks, beri nama bertanggal, misalnya cadangan-tpq-2026-12-08.json, "
        "lalu simpan di tempat aman. Berkas ini memuat data pribadi santri; jangan dibagikan "
        "sembarangan.",
        align="justify",
    )

    m.h2("14.4 Memulihkan data")
    m.p(
        "Pemulihan dilakukan dengan menulis kembali nilai JSON ke kunci yang sama, lalu memuat "
        "ulang halaman. Pastikan teks JSON tidak terpotong dan berasal dari versi aplikasi yang "
        "sama. Salah menempel dapat membuat data tidak terbaca.",
        align="justify",
    )
    m.code("localStorage.setItem('tpq-data-v3', '<tempel JSON cadangan>')\nlocation.reload()")
    m.callout(
        "warn",
        "Cadangan menggantikan data saat ini",
        "Memulihkan cadangan akan menimpa seluruh data yang sedang tersimpan. Buat cadangan baru "
        "sebelum memulihkan, agar data terbaru tidak hilang.",
    )

    m.h2("14.5 Berpindah perangkat")
    m.p(
        "Karena tidak ada sinkronisasi, memindahkan pekerjaan ke perangkat lain memerlukan dua "
        "langkah: mencadangkan data dari perangkat lama, lalu memulihkannya di perangkat baru. "
        "Pastikan aplikasi di perangkat baru memakai versi yang sama agar struktur data cocok.",
        align="justify",
    )
    m.p(
        "Cara paling aman untuk penggunaan jangka panjang adalah menyiapkan backend dan basis data "
        "di lingkungan produksi. Dengan begitu, data tersimpan terpusat, dapat diakses dari "
        "beberapa perangkat, dan memiliki mekanisme pencadangan yang lebih baik.",
        align="justify",
    )

    m.h2("14.6 Rutinitas perawatan")
    m.table(
        ["Waktu", "Pekerjaan", "Tujuan"],
        [
            ["Setiap hari", "Periksa kegiatan terbaru dan pastikan tidak ada data uji yang tertinggal.", "Menjaga kualitas tampilan."],
            ["Setiap minggu", "Cadangkan data dan periksa jumlah santri per kelas.", "Mengurangi risiko kehilangan data dan menjaga keseimbangan kelas."],
            ["Setiap bulan", "Perbarui foto beranda dan dokumentasi kegiatan.", "Membuat website terasa hidup."],
            ["Setiap semester", "Ganti password administrator dan tinjau data pengajar.", "Menjaga keamanan dan akurasi."],
            ["Sebelum publikasi", "Ganti WhatsApp, tautan pendaftaran, alamat, dan password demo.", "Memastikan website siap dipakai masyarakat."],
        ],
        [3.0, 8.6, 4.8],
        caption="Rutinitas perawatan yang disarankan.",
        size=8.5,
    )

    m.h2("14.7 Kesiapan produksi")
    m.p(
        "Sebelum website dibagikan kepada orang tua dan masyarakat, periksa daftar berikut. "
        "Butir-butir ini mencegah kesalahan yang paling sering terjadi setelah publikasi.",
        align="justify",
    )
    m.ordered(
        [
            "Ganti nomor WhatsApp contoh 0895xxxxxxxx dengan nomor resmi TPQ.",
            "Ganti tautan pendaftaran contoh dengan formulir yang benar.",
            "Periksa alamat, tautan Instagram, Facebook, dan Google Maps.",
            "Ganti password demo admin12345 dengan password yang kuat.",
            "Hapus kegiatan dan santri contoh yang tidak sesuai data nyata.",
            "Unggah foto beranda dan dokumentasi dengan kualitas yang layak.",
            "Uji tampilan di ponsel dan desktop.",
            "Siapkan cadangan data awal dan catat prosedur pemulihannya.",
        ]
    )

    m.h2("14.8 Dashboard di ponsel")
    m.p(
        "Dashboard juga dapat dibuka dari ponsel. Sidebar berubah menjadi panel yang terbuka dari "
        "tombol hamburger, sedangkan tabel berubah menjadi kartu per baris. Pada layar kecil, "
        "gunakan mode potret dan perbesar bila perlu membaca angka pada grafik.",
        align="justify",
    )
    m.figure_pair(
        [
            ("40-mobile-admin.jpg", "Ringkasan dashboard pada ponsel dengan kartu statistik tersusun vertikal.", "screens"),
            ("41-mobile-admin-menu.jpg", "Sidebar admin pada ponsel yang terbuka dari tombol hamburger.", "screens"),
        ],
        width_each=6.7,
    )
    m.p(
        "Untuk mengelola data dalam jumlah besar, desktop tetap lebih nyaman karena tabel "
        "menampilkan lebih banyak kolom sekaligus. Ponsel cocok untuk pemeriksaan cepat, "
        "menambah satu data, atau memverifikasi perubahan setelah bepergian.",
        align="justify",
    )

    m.callout(
        "note",
        "Data pribadi",
        "Cadangan JSON memuat nama, tempat/tanggal lahir, dan alamat santri. Perlakukan berkas "
        "cadangan sebagai dokumen sensitif. Simpan hanya di perangkat atau penyimpanan yang "
        "terlindungi.",
    )

    m.callout(
        "important",
        "Poin penting Bab 14",
        "Data tersimpan di tpq-data-v3 dan terikat pada peramban. Cadangkan sebelum membersihkan "
        "data situs. Untuk penggunaan jangka panjang dan multiperangkat, siapkan backend dan "
        "basis data.",
    )
