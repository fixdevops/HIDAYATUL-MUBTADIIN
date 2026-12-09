# Manual Book Website TPQ Hidayatul Mubtadiin

**Versi:** 1.0  
**Lokasi:** Tlogohaji, Sumberrejo, Bojonegoro  
**Teknologi:** React + TypeScript + Supabase

---

## Daftar Isi

1. [Pendahuluan](#1-pendahuluan)
2. [Struktur Website](#2-struktur-website)
3. [Halaman Publik](#3-halaman-publik)
   - 3.1 [Beranda](#31-beranda)
   - 3.2 [Informasi](#32-informasi)
   - 3.3 [Profil](#33-profil)
4. [Masuk ke Panel Admin](#4-masuk-ke-panel-admin)
5. [Panel Admin — Navigasi](#5-panel-admin--navigasi)
6. [Ringkasan (Dashboard)](#6-ringkasan-dashboard)
7. [Kelola Beranda](#7-kelola-beranda)
8. [Kelola Informasi](#8-kelola-informasi)
   - 8.1 [Dokumentasi Kegiatan](#81-dokumentasi-kegiatan)
   - 8.2 [Pengaturan Kontak & Pendaftaran](#82-pengaturan-kontak--pendaftaran)
9. [Kelola Profil](#9-kelola-profil)
   - 9.1 [Data Pengajar](#91-data-pengajar)
   - 9.2 [Data Kelas](#92-data-kelas)
10. [Kelola Data Santri & Pengajar](#10-kelola-data-santri--pengajar)
11. [Kelola Akun Admin](#11-kelola-akun-admin)
12. [Tambah & Edit Data (Form Universal)](#12-tambah--edit-data-form-universal)
13. [Keluar dari Panel Admin](#13-keluar-dari-panel-admin)
14. [Catatan Penting](#14-catatan-penting)

---

## 1. Pendahuluan

Website TPQ Hidayatul Mubtadiin adalah website resmi Taman Pendidikan Al-Qur'an Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro. Website ini dibangun untuk dua keperluan:

**Untuk masyarakat umum:**
- Menampilkan profil dan informasi TPQ
- Memperlihatkan dokumentasi kegiatan
- Menyediakan akses pendaftaran santri baru
- Menampilkan kontak dan lokasi TPQ

**Untuk pengelola TPQ (admin):**
- Mengelola seluruh konten website tanpa perlu keahlian pemrograman
- Menyimpan dan mengelola data pengajar, santri, dan kelas
- Memperbarui informasi pendaftaran dan kontak
- Menambah dokumentasi kegiatan

Semua perubahan yang dilakukan admin **langsung tampil** di website tanpa perlu proses tambahan.

---

## 2. Struktur Website

Website terdiri dari dua area utama:

| Area | Alamat URL | Siapa yang Mengakses |
|---|---|---|
| Beranda publik | `[url-website]/` | Semua pengunjung |
| Halaman Informasi | `[url-website]/informasi` | Semua pengunjung |
| Halaman Profil | `[url-website]/profil` | Semua pengunjung |
| Login admin | `[url-website]/login` | Pengelola TPQ |
| Panel admin | `[url-website]/admin` | Pengelola TPQ (harus login) |

---

## 3. Halaman Publik

Halaman publik dapat diakses oleh siapa saja tanpa perlu login. Di setiap halaman terdapat navigasi atas (Header) dan bagian bawah (Footer) beserta tombol WhatsApp mengambang di sudut kanan bawah.

### 3.1 Beranda

Halaman utama yang pertama dilihat pengunjung. Berisi:

**1. Hero (Sambutan Utama)**  
Bagian paling atas dengan foto latar, teks sambutan singkat, dan dua tombol:
- **Daftar sekarang** — mengarah ke link pendaftaran (Google Form atau halaman informasi)
- **Kenali pengajar kami** — mengarah ke halaman Profil

Di bawah tombol terdapat angka statistik yang diperbarui secara otomatis: jumlah santri, jumlah kelas, dan jumlah pengajar.

**2. Keunggulan TPQ**  
Empat poin keunggulan: Bimbingan bertahap, Kelas kecil & terarah, Adab & pembiasaan, Laporan perkembangan.

**3. Tentang Kami**  
Foto dan deskripsi singkat tentang visi dan suasana belajar di TPQ.

**4. Program & Kelas**  
Daftar kelas yang tersedia beserta jumlah santri di masing-masing kelas. Data diambil langsung dari database.

**5. Alur Pendampingan**  
Empat langkah proses belajar: Pendaftaran → Pemetaan kemampuan → Pembiasaan harian → Evaluasi & laporan.

**6. Momen Terbaru**  
Tiga dokumentasi kegiatan terbaru yang diambil dari database.

**7. CTA Pendaftaran**  
Tombol daftar dan tombol hubungi kami via WhatsApp.

---

### 3.2 Informasi

Halaman yang menampilkan dokumentasi kegiatan dan informasi pendaftaran.

**Galeri Dokumentasi Kegiatan**  
Semua foto kegiatan yang sudah ditambahkan admin ditampilkan dalam bentuk grid. Klik salah satu foto untuk membuka tampilan lebih besar (lightbox). Di dalam lightbox, gunakan panah kiri/kanan untuk berpindah antar foto atau tekan tombol silang (×) untuk menutup.

**Penerimaan Santri Baru**  
Dua tombol aksi:
- **Daftar sekarang** — membuka link pendaftaran (diatur admin) di tab baru
- **Hubungi kami** — membuka WhatsApp ke nomor TPQ

Alamat fisik TPQ juga ditampilkan di bagian ini untuk calon wali santri yang ingin datang langsung.

> Bagian ini bisa diakses langsung dari halaman lain melalui tautan yang berakhiran `#pendaftaran`.

---

### 3.3 Profil

Halaman yang menampilkan tim pengajar dan daftar kelas.

**Tim Pengajar**  
Daftar semua pengajar yang terdaftar, ditampilkan dengan avatar inisial, nama lengkap, dan jabatan.

**Kelas & Santri**  
Tabel semua kelas beserta keterangan, jumlah santri, dan bar progres visual yang menunjukkan perbandingan jumlah santri antar kelas.

---

## 4. Masuk ke Panel Admin

Panel admin hanya dapat diakses oleh pengelola TPQ yang memiliki akun.

**Langkah masuk:**

1. Buka browser dan kunjungi `[url-website]/login`
2. Masukkan **Username** dan **Password**
3. Klik tombol **Masuk ke dashboard**
4. Jika berhasil, Anda akan diarahkan ke halaman Ringkasan admin

Jika username atau password salah, akan muncul pesan kesalahan berwarna merah. Periksa kembali username dan password Anda.

> **Penting:** Setiap kali menutup browser atau me-refresh halaman, Anda akan diminta login kembali. Ini adalah fitur keamanan yang disengaja.

---

## 5. Panel Admin — Navigasi

Setelah berhasil masuk, Anda akan melihat tampilan panel admin dengan sidebar navigasi di sebelah kiri.

### Navigasi Sidebar

**Grup Konten:**
| Menu | Fungsi |
|---|---|
| Ringkasan | Tampilan ikhtisar semua data dan pintasan cepat |
| Beranda | Edit foto dan deskripsi halaman depan website |
| Informasi | Kelola kegiatan dan pengaturan kontak/pendaftaran |
| Profil | Kelola data pengajar dan kelas |

**Grup Sistem:**
| Menu | Fungsi |
|---|---|
| Data | Lihat dan kelola semua data pengajar dan santri |
| Akun | Ubah username dan password admin |

### Header Admin

Di bagian atas terdapat:
- **Breadcrumb** — menunjukkan halaman yang sedang dibuka (contoh: Admin › Ringkasan)
- **Tombol "Lihat website"** — membuka tampilan website publik di tab baru
- **Avatar admin** — menampilkan username yang sedang login

### Mobile

Di perangkat mobile, sidebar tersembunyi secara default. Ketuk ikon menu (☰) di pojok kiri atas untuk membukanya. Ketuk area gelap di luar sidebar untuk menutupnya.

---

## 6. Ringkasan (Dashboard)

Halaman pertama yang muncul setelah login. Berisi gambaran umum kondisi TPQ.

**Sapaan personalisasi**  
Menampilkan nama admin yang login, tanggal hari ini, dan ringkasan data. Tersedia dua tombol cepat: Edit beranda dan Kelola kegiatan.

**Statistik 4 kartu**  
Menampilkan jumlah total: Pengajar, Santri, Kelas, dan Kegiatan.

**Sebaran santri per kelas**  
Diagram batang horizontal yang menunjukkan jumlah santri di setiap kelas secara visual. Klik "Kelola" untuk pergi ke halaman Profil.

**Aksi cepat**  
Pintasan ke: Tambah pengajar, Tambah santri, Tambah kegiatan, dan Perbarui akun.

**Kegiatan terbaru**  
Tiga kegiatan yang baru saja ditambahkan, dengan thumbnail dan tombol edit langsung.

**Tim pengajar**  
Empat pengajar yang terdaftar, ditampilkan dengan avatar inisial.

---

## 7. Kelola Beranda

**Menu:** Beranda  
**URL:** `/admin/beranda`

Halaman ini digunakan untuk mengedit dua seksi utama pada halaman depan website.

### Seksi 01 — Bagian Utama (Hero)

Bagian ini tampil paling atas di halaman Beranda publik.

**Foto bagian:**
1. Klik area foto atau seret file gambar ke dalamnya
2. Pilih file JPG atau PNG dari komputer Anda
3. Gambar akan dikompres otomatis
4. Disarankan menggunakan foto dengan rasio lanskap (lebih lebar dari tinggi)

**Deskripsi:**
- Tulis 2–4 kalimat singkat yang menggambarkan suasana belajar di TPQ
- Teks ini tampil di bawah judul besar pada hero website

### Seksi 02 — Bagian Kedua (Tentang Kami)

Bagian ini tampil pada blok "Tentang Kami" di bawah hero.

**Foto bagian:** Sama dengan cara di atas, disarankan foto yang lebih personal/hangat

**Deskripsi:**
- Tulis deskripsi yang lebih panjang dan detail tentang visi atau pendekatan belajar TPQ

### Menyimpan

- Tombol **Simpan beranda** muncul sebagai bar melayang di sudut kanan bawah
- Tombol hanya aktif (bisa diklik) jika ada perubahan yang belum disimpan
- Setelah disimpan, akan muncul notifikasi hijau "Beranda berhasil disimpan"
- Perubahan langsung tampil di website publik

---

## 8. Kelola Informasi

**Menu:** Informasi  
**URL:** `/admin/informasi`

Halaman ini terbagi menjadi dua bagian: dokumentasi kegiatan dan pengaturan kontak.

### 8.1 Dokumentasi Kegiatan

Bagian ini menampilkan semua dokumentasi kegiatan dalam bentuk tabel.

**Menambah kegiatan:**
1. Klik tombol **Tambah kegiatan** di kanan atas
2. Isi form yang muncul (lihat bagian [Form Universal](#12-tambah--edit-data-form-universal))
3. Klik **Simpan kegiatan**

**Mengedit kegiatan:**
1. Klik ikon pensil (✏) di baris kegiatan yang ingin diedit
2. Ubah data yang perlu diperbarui
3. Klik **Simpan perubahan**

**Menghapus kegiatan:**
1. Klik ikon tempat sampah (🗑) di baris yang ingin dihapus
2. Muncul dialog konfirmasi — klik **Hapus** untuk melanjutkan atau **Batal** untuk membatalkan

> Penghapusan bersifat permanen dan tidak dapat dibatalkan.

---

### 8.2 Pengaturan Kontak & Pendaftaran

Form untuk mengatur informasi yang tampil di halaman publik terkait pendaftaran dan cara menghubungi TPQ.

| Field | Keterangan |
|---|---|
| **Link pendaftaran** | URL Google Form atau link pendaftaran lainnya. Tombol "Daftar sekarang" di website akan mengarah ke sini. |
| **Nomor WhatsApp** | Nomor dalam format `08xx...`. Tombol WhatsApp di website dan tombol "Hubungi kami" akan menggunakan nomor ini. |
| **Instagram** | Nama atau URL halaman Instagram TPQ |
| **Facebook** | Nama atau URL halaman Facebook TPQ |
| **Link Google Maps** | URL Google Maps ke lokasi TPQ. Bisa disalin dari browser saat membuka lokasi di Google Maps. |
| **Alamat** | Alamat lengkap TPQ yang tampil di footer dan halaman informasi |

Klik **Simpan pengaturan** setelah mengisi atau mengubah data. Perubahan langsung tampil di semua bagian website yang menampilkan informasi ini.

---

## 9. Kelola Profil

**Menu:** Profil  
**URL:** `/admin/profil`

Halaman ini terbagi menjadi dua seksi: Pengajar dan Kelas.

### 9.1 Data Pengajar

Menampilkan semua pengajar yang terdaftar dalam tabel dengan kolom Nama dan Jabatan.

**Menambah pengajar:**
1. Klik tombol **Tambah pengajar**
2. Isi form (lihat bagian [Form Universal](#12-tambah--edit-data-form-universal))
3. Klik **Simpan pengajar**

**Field pengajar:**
| Field | Wajib | Keterangan |
|---|---|---|
| Nama lengkap | Ya | Nama lengkap pengajar |
| Jabatan | Tidak | Contoh: Ustadz, Ustadzah |
| Tempat, tanggal lahir | Tidak | Contoh: Bojonegoro, 1 Januari 1990 |
| Alamat | Tidak | Alamat tempat tinggal pengajar |

**Mengedit atau menghapus:** Klik ikon ✏ atau 🗑 di baris yang sesuai.

---

### 9.2 Data Kelas

Menampilkan semua kelas yang tersedia dalam tabel dengan kolom Nama Kelas dan Keterangan.

**Menambah kelas:**
1. Klik tombol **Tambah kelas**
2. Isi form (lihat bagian [Form Universal](#12-tambah--edit-data-form-universal))
3. Klik **Simpan kelas**

**Field kelas:**
| Field | Wajib | Keterangan |
|---|---|---|
| Nama kelas | Ya | Contoh: Kelas 1, Kelas 2 |
| Keterangan | Tidak | Deskripsi singkat materi atau tingkatan |

**Mengedit atau menghapus:** Klik ikon ✏ atau 🗑 di baris yang sesuai.

> **Perhatian:** Jika sebuah kelas dihapus, semua santri yang terdaftar di kelas tersebut akan otomatis dilepas dari kelas (tidak terhapus datanya, hanya status kelasnya menjadi kosong).

---

## 10. Kelola Data Santri & Pengajar

**Menu:** Data  
**URL:** `/admin/data`

Halaman ini menampilkan semua data pengajar dan santri secara lengkap dalam satu tempat, dilengkapi fitur pencarian.

### Pencarian

Ketik nama di kolom pencarian untuk memfilter data pengajar dan santri secara bersamaan. Chip counter di sebelah kanan menunjukkan jumlah data yang sesuai. Klik tombol × untuk menghapus hasil pencarian.

### Tabel Pengajar

Menampilkan nama, tempat tanggal lahir, dan alamat setiap pengajar. Tombol Tambah, Edit, dan Hapus tersedia.

### Tabel Santri

Menampilkan nama, tempat tanggal lahir, alamat, dan kelas setiap santri.

**Menambah santri:**
1. Klik tombol **Tambah santri**
2. Isi form (lihat bagian [Form Universal](#12-tambah--edit-data-form-universal))
3. Klik **Simpan santri**

**Field santri:**
| Field | Wajib | Keterangan |
|---|---|---|
| Nama lengkap | Ya | Nama lengkap santri |
| Tempat, tanggal lahir | Tidak | Contoh: Bojonegoro, 1 Januari 2015 |
| Alamat | Tidak | Alamat tempat tinggal santri |
| Kelas | Tidak | Pilih dari daftar kelas yang tersedia. Jika kelas belum ada, tambahkan dulu di menu Profil. |

**Mengedit atau menghapus:** Klik ikon ✏ atau 🗑 di baris yang sesuai.

---

## 11. Kelola Akun Admin

**Menu:** Akun  
**URL:** `/admin/akun`

Halaman ini digunakan untuk mengubah username dan password yang dipakai untuk masuk ke panel admin.

### Mengubah Username

1. Isi field **Username baru** dengan username yang diinginkan
2. Kosongkan field Password jika tidak ingin mengubah password
3. Klik **Simpan akun**

### Mengubah Password

1. Kosongkan field Username jika tidak ingin mengubah username
2. Isi field **Password baru** (minimal 6 karakter)
3. Klik ikon mata untuk melihat/menyembunyikan password
4. Klik **Simpan akun**

### Mengubah Keduanya

Isi kedua field (Username baru dan Password baru) lalu klik **Simpan akun**.

> **Penting:** Setelah menyimpan, gunakan username dan password baru untuk login berikutnya. Catat di tempat yang aman karena password tidak bisa ditampilkan kembali dari sistem.

---

## 12. Tambah & Edit Data (Form Universal)

Semua form untuk menambah atau mengedit data (pengajar, santri, kelas, kegiatan) menggunakan tampilan yang sama.

### Navigasi Form

- Tombol **Kembali** di kanan atas: membatalkan dan kembali ke halaman sebelumnya tanpa menyimpan
- Tombol **Batal** di bawah form: sama dengan tombol Kembali
- Tombol **Simpan** di bawah kanan: menyimpan data dan kembali ke halaman sebelumnya

### Jenis Field

**Text** — Kotak isian satu baris biasa. Contoh: nama, jabatan, tempat tanggal lahir.

**Textarea** — Kotak isian banyak baris. Contoh: alamat, deskripsi kegiatan.

**Kelas (dropdown)** — Pilihan kelas dari daftar yang tersedia. Pilih "Tanpa kelas" jika santri belum ditempatkan di kelas manapun.

**Foto (image drop)** — Area unggah foto kegiatan.
1. Klik area foto atau seret file ke dalamnya
2. Pilih file JPG atau PNG
3. Foto akan dikompres otomatis
4. Klik area foto lagi untuk menggantinya

### Validasi

Field yang bertanda **\*** (bintang merah) wajib diisi. Jika field wajib dikosongkan dan tombol Simpan diklik, akan muncul pesan kesalahan berwarna merah di bawah form.

### Notifikasi

Setelah data berhasil disimpan, akan muncul notifikasi hijau di sudut kanan atas layar selama beberapa detik.

---

## 13. Keluar dari Panel Admin

Ada dua cara keluar dari panel admin:

**Cara 1 — Tombol Logout di sidebar:**
1. Klik ikon logout (→) di sudut kiri bawah sidebar, di sebelah nama admin
2. Anda akan keluar dan diarahkan ke halaman beranda website

**Cara 2 — Tutup browser atau tab:**
Sesi admin akan otomatis berakhir saat tab atau browser ditutup. Membuka kembali website akan meminta login ulang.

---

## 14. Catatan Penting

### Keamanan

- **Jangan bagikan username dan password** kepada pihak yang tidak berwenang.
- **Segera ganti password** jika merasa akun diakses oleh pihak lain. Lakukan di menu **Akun**.
- Login ulang diperlukan setiap kali browser ditutup atau halaman di-refresh. Ini adalah fitur keamanan yang melindungi akun Anda.

### Perubahan Langsung Tampil

Semua perubahan yang disimpan langsung tampil di website publik tanpa jeda. Pastikan data yang diisi sudah benar sebelum menyimpan.

### Penghapusan Data

Penghapusan data bersifat **permanen**. Selalu baca dialog konfirmasi sebelum menekan tombol Hapus. Data yang sudah dihapus tidak dapat dipulihkan.

### Hapus Kelas

Menghapus kelas **tidak** menghapus data santri yang ada di kelas tersebut. Santri tetap ada di database, namun status kelasnya akan menjadi kosong. Anda perlu memindahkan santri tersebut ke kelas lain secara manual melalui menu **Data**.

### Foto & Gambar

- Format yang didukung: JPG dan PNG
- Foto dikompres otomatis saat diunggah
- Untuk foto hero (beranda), gunakan foto horizontal/lanskap dengan pencahayaan yang baik
- Untuk foto kegiatan, rasio 2:1 (lebih lebar dari tinggi) memberikan tampilan terbaik

### Link Pendaftaran

Jika menggunakan Google Form sebagai link pendaftaran:
1. Buka Google Form Anda
2. Klik tombol **Kirim** di Google Form
3. Salin link yang muncul
4. Tempelkan di field **Link pendaftaran** pada menu **Informasi**

### Nomor WhatsApp

Isi nomor WhatsApp tanpa tanda hubung atau spasi. Contoh benar: `085123456789`. Sistem akan otomatis memformatnya menjadi tautan WhatsApp.

---

*Dokumen ini disusun untuk keperluan pengelolaan website TPQ Hidayatul Mubtadiin, Tlogohaji, Sumberrejo, Bojonegoro.*
