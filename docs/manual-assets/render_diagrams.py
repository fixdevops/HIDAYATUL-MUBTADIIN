from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
OUT = ROOT / "docs" / "manual-assets" / "figures"
SRC = ROOT / "docs" / "manual-assets" / "diagram-src"
OUT.mkdir(parents=True, exist_ok=True)
SRC.mkdir(parents=True, exist_ok=True)

FONT_FRAUNCES = (ROOT / "node_modules/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2").as_uri()
FONT_JAKARTA = (
    ROOT / "node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2"
).as_uri()
HERO = (ROOT / "public/images/hero.webp").as_uri()
ABOUT = (ROOT / "public/images/about.webp").as_uri()

BASE_CSS = f"""
@font-face {{ font-family: 'Fraunces'; src: url('{FONT_FRAUNCES}') format('woff2'); font-weight: 100 900; }}
@font-face {{ font-family: 'Jakarta'; src: url('{FONT_JAKARTA}') format('woff2'); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'Jakarta', sans-serif; color: #121915; background: #f7f4ec; -webkit-font-smoothing: antialiased; }}
.serif {{ font-family: 'Fraunces', serif; }}
"""

cover = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 1240px; height: 1754px; overflow: hidden; position: relative; }}
.hero {{ position: absolute; inset: 0 0 auto 0; height: 1030px; overflow: hidden; background: #121e16; }}
.hero img {{ width: 100%; height: 100%; object-fit: cover; object-position: 55% 42%; opacity: .58; }}
.hero .shade1 {{ position: absolute; inset: 0; background: linear-gradient(90deg, rgba(18,30,22,.96) 0%, rgba(18,30,22,.72) 46%, rgba(18,30,22,.18) 100%); }}
.hero .shade2 {{ position: absolute; inset: 0; background: linear-gradient(0deg, #f7f4ec 0%, rgba(247,244,236,0) 24%, rgba(18,30,22,.1) 100%); }}
.top {{ position: absolute; top: 58px; left: 74px; right: 74px; display: flex; align-items: center; justify-content: space-between; color: #f7f4ec; }}
.brand {{ display: flex; align-items: center; gap: 16px; }}
.logo {{ width: 58px; height: 58px; border-radius: 4px; background: #e9dbb4; display: grid; place-items: center; }}
.logo svg {{ width: 44px; height: 44px; }}
.brandname {{ font-size: 19px; font-weight: 700; letter-spacing: -.01em; }}
.brandsub {{ margin-top: 4px; font-size: 10.5px; letter-spacing: .2em; text-transform: uppercase; color: rgba(247,244,236,.55); font-weight: 700; }}
.version {{ border: 1px solid rgba(247,244,236,.32); padding: 10px 18px; font-size: 11px; letter-spacing: .18em; text-transform: uppercase; font-weight: 700; color: #e9dbb4; }}
.hero-copy {{ position: absolute; top: 355px; left: 74px; width: 900px; color: #f7f4ec; }}
.eyebrow {{ display: flex; align-items: center; gap: 14px; font-size: 12px; letter-spacing: .24em; text-transform: uppercase; font-weight: 700; color: #dcc690; }}
.eyebrow:before {{ content: ''; width: 46px; height: 1px; background: #c3a668; }}
h1 {{ margin-top: 30px; font-family: 'Fraunces'; font-size: 92px; line-height: .98; letter-spacing: -.035em; font-weight: 600; }}
h1 em {{ font-style: normal; color: #e9dbb4; }}
.sub {{ margin-top: 28px; font-size: 27px; line-height: 1.36; letter-spacing: -.015em; font-weight: 600; color: rgba(247,244,236,.92); max-width: 800px; }}
.tag {{ margin-top: 26px; width: 610px; font-size: 15px; line-height: 1.75; color: rgba(247,244,236,.6); }}
.bottom {{ position: absolute; left: 74px; right: 74px; top: 1090px; }}
.rule {{ height: 3px; background: #b3924f; width: 92px; }}
.cols {{ display: flex; gap: 74px; margin-top: 46px; }}
.col h4 {{ font-size: 10px; letter-spacing: .22em; text-transform: uppercase; color: #8a7a5b; font-weight: 700; }}
.col .big {{ margin-top: 12px; font-size: 21px; font-weight: 700; letter-spacing: -.01em; }}
.col .small {{ margin-top: 7px; font-size: 13px; line-height: 1.65; color: #59635b; }}
.col {{ flex: 1; }}
.meta {{ margin-left: auto; width: 360px; border-left: 1px solid #ddd5c4; padding-left: 30px; }}
.meta .row {{ display: flex; justify-content: space-between; gap: 18px; padding: 8px 0; font-size: 12.5px; color: #59635b; }}
.meta .row b {{ color: #1a2a20; font-weight: 700; }}
.badge {{ display: inline-flex; align-items: center; gap: 8px; margin-top: 16px; background: #eef2ee; border: 1px solid #d7e1d8; color: #2c4233; font-size: 11px; font-weight: 700; padding: 7px 12px; letter-spacing: .08em; text-transform: uppercase; }}
.badge i {{ width: 7px; height: 7px; border-radius: 50%; background: #4f6b56; display: block; }}
.statline {{ margin-top: 52px; display: flex; align-items: center; gap: 18px; padding-top: 24px; border-top: 1px solid #e2dbcb; font-size: 12.5px; color: #59635b; }}
.statline b {{ color: #1a2a20; font-size: 17px; font-family: 'Fraunces'; }}
.statline span {{ display: inline-flex; gap: 8px; align-items: baseline; }}
.dot {{ width: 4px; height: 4px; background: #b3924f; border-radius: 50%; }}
.foot {{ position: absolute; left: 74px; right: 74px; bottom: 46px; display: flex; justify-content: space-between; font-size: 10.5px; letter-spacing: .16em; text-transform: uppercase; color: #8b938c; font-weight: 700; }}
</style></head><body>
<div class="hero">
  <img src="{HERO}" alt="">
  <div class="shade1"></div><div class="shade2"></div>
</div>
<div class="top">
  <div class="brand">
    <div class="logo"><svg viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1a2a20"/><path d="M18 48V30c0-7.7 6.3-14 14-14s14 6.3 14 14v18" fill="none" stroke="#e0c083" stroke-width="3" stroke-linejoin="round"/><path d="M32 17l2.3 5.2 5.2 2.3-5.2 2.3L32 32l-2.3-5.2-5.2-2.3 5.2-2.3z" fill="#e0c083"/><path d="M21 51c3.2-2.7 7-4 11-4s7.8 1.3 11 4" fill="none" stroke="#e0c083" stroke-width="2.6" stroke-linecap="round"/></svg></div>
    <div><div class="brandname">Hidayatul Mubtadiin</div><div class="brandsub">TPQ · Tlogohaji</div></div>
  </div>
  <div class="version">Manual Book · 1.0</div>
</div>
<div class="hero-copy">
  <div class="eyebrow">Panduan resmi pengguna</div>
  <h1>Panduan<br><em>Penggunaan</em></h1>
  <div class="sub">Website &amp; Sistem Informasi<br>TPQ Hidayatul Mubtadi'in</div>
  <div class="tag">Langkah demi langkah mengakses halaman publik, masuk ke area admin, serta mengelola beranda, informasi kegiatan, profil pengajar, kelas, data santri, dan akun.</div>
</div>
<div class="bottom">
  <div class="rule"></div>
  <div class="cols">
    <div class="col"><h4>Disusun oleh</h4><div class="big">Tim AXORA</div><div class="small">Mata Kuliah Manajemen Proyek TI<br>Program Studi Teknologi Informasi</div></div>
    <div class="col"><h4>Diserahkan kepada</h4><div class="big">Pengurus TPQ</div><div class="small">TPQ Hidayatul Mubtadi'in<br>Tlogohaji, Sumberrejo, Bojonegoro</div></div>
    <div class="meta">
      <div class="row"><span>Tanggal</span><b>8 Desember 2026</b></div>
      <div class="row"><span>Versi</span><b>1.0 (Final)</b></div>
      <div class="row"><span>Bahasa</span><b>Indonesia</b></div>
      <div class="badge"><i></i>Siap digunakan</div>
    </div>
  </div>
  <div class="statline"><span><b>14</b> bab</span><div class="dot"></div><span><b>35+</b> gambar</span><div class="dot"></div><span><b>25+</b> tabel</span><div class="dot"></div><span>Panduan langkah demi langkah</span></div>
</div>
<div class="foot"><span>AXORA · 2026</span><span>Dokumen internal &amp; mitra</span></div>
</body></html>"""

back = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 1240px; height: 1754px; overflow: hidden; position: relative; background: #121e16; color: #f7f4ec; }}
.bg {{ position: absolute; inset: 0; background: radial-gradient(120% 90% at 20% 0%, #223529 0%, #121e16 58%); }}
.grain {{ position: absolute; inset: 0; opacity: .18; background-image: radial-gradient(rgba(255,255,255,.16) 1px, transparent 1px); background-size: 22px 22px; }}
.wrap {{ position: absolute; inset: 0; padding: 92px; display: flex; flex-direction: column; }}
.logo {{ width: 76px; height: 76px; border-radius: 6px; background: rgba(233,219,180,.1); border: 1px solid rgba(233,219,180,.28); display: grid; place-items: center; }}
.logo svg {{ width: 54px; height: 54px; }}
.name {{ margin-top: 34px; font-family: 'Fraunces'; font-size: 39px; line-height: 1.12; letter-spacing: -.02em; }}
.name span {{ display: block; color: #dcc690; }}
.quote {{ margin-top: 70px; width: 720px; font-family: 'Fraunces'; font-size: 35px; line-height: 1.42; letter-spacing: -.015em; color: rgba(247,244,236,.92); }}
.quote i {{ color: #dcc690; }}
.rule {{ margin-top: 64px; width: 92px; height: 3px; background: #b3924f; }}
.info {{ margin-top: 46px; display: flex; gap: 70px; }}
.info h5 {{ font-size: 10px; letter-spacing: .22em; text-transform: uppercase; color: #c3a668; font-weight: 700; }}
.info p {{ margin-top: 12px; font-size: 13.5px; line-height: 1.7; color: rgba(247,244,236,.55); }}
.foot {{ margin-top: auto; padding-top: 30px; border-top: 1px solid rgba(247,244,236,.14); display: flex; justify-content: space-between; font-size: 10.5px; letter-spacing: .18em; text-transform: uppercase; color: rgba(247,244,236,.38); font-weight: 700; }}
</style></head><body>
<div class="bg"></div><div class="grain"></div>
<div class="wrap">
  <div class="logo"><svg viewBox="0 0 64 64"><path d="M18 48V30c0-7.7 6.3-14 14-14s14 6.3 14 14v18" fill="none" stroke="#e0c083" stroke-width="3" stroke-linejoin="round"/><path d="M32 17l2.3 5.2 5.2 2.3-5.2 2.3L32 32l-2.3-5.2-5.2-2.3 5.2-2.3z" fill="#e0c083"/><path d="M21 51c3.2-2.7 7-4 11-4s7.8 1.3 11 4" fill="none" stroke="#e0c083" stroke-width="2.6" stroke-linecap="round"/></svg></div>
  <div class="name">TPQ Hidayatul<br><span>Mubtadi'in</span></div>
  <div class="quote">“Sebaik-baik kalian adalah yang <i>belajar Al-Qur'an</i> dan mengajarkannya.”<br><span style="display:block;margin-top:26px;font-family:'Jakarta';font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:rgba(247,244,236,.42);font-weight:700;">HR. Bukhari</span></div>
  <div class="rule"></div>
  <div class="info">
    <div style="width:300px"><h5>Alamat</h5><p>Jl. Sutodongso, Desa Tlogohaji<br>(RT 03 / RW 01), Kecamatan Sumberrejo<br>Bojonegoro, Jawa Timur</p></div>
    <div style="width:280px"><h5>Dokumen</h5><p>Manual Book v1.0<br>Disusun oleh Tim AXORA<br>Desember 2026</p></div>
  </div>
  <div class="foot"><span>AXORA · Manajemen Proyek TI</span><span>Terima kasih</span></div>
</div>
</body></html>"""

sitemap = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 1800px; height: 1040px; padding: 64px 74px; }}
.head {{ display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 1px solid #ddd5c4; padding-bottom: 26px; }}
.eyebrow {{ font-size: 12px; letter-spacing: .22em; text-transform: uppercase; color: #8f7139; font-weight: 700; }}
h1 {{ margin-top: 12px; font-family: 'Fraunces'; font-size: 44px; letter-spacing: -.025em; font-weight: 600; }}
.sub {{ font-size: 14px; color: #59635b; max-width: 470px; line-height: 1.65; text-align: right; }}
.panels {{ position: relative; display: flex; gap: 44px; margin-top: 42px; }}
.panel {{ flex: 1; border: 1px solid #ddd5c4; background: #fffdf8; padding: 26px 26px 24px; position: relative; }}
.panel.dark {{ background: #f2f5f0; }}
.panel > svg.wires {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; pointer-events: none; }}
.panel > .phead, .panel > .root, .panel > .loginbar, .panel > .cards {{ position: relative; z-index: 1; }}
.phead {{ display: flex; align-items: center; justify-content: space-between; }}
.ptitle {{ font-family: 'Fraunces'; font-size: 25px; letter-spacing: -.02em; }}
.pkind {{ font-size: 10px; font-weight: 700; letter-spacing: .18em; text-transform: uppercase; color: #8f7139; border: 1px solid #e2d4b5; padding: 6px 10px; background: #fbf7ec; }}
.root {{ margin: 30px auto 0; width: 250px; background: #1a2a20; color: #f7f4ec; text-align: center; padding: 14px 16px; font-weight: 700; font-size: 14px; letter-spacing: .02em; }}
.root small {{ display: block; font-weight: 500; color: rgba(247,244,236,.55); font-size: 10.5px; margin-top: 4px; letter-spacing: .06em; }}
.cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 28px; }}
.card {{ border: 1px solid #e0dacb; background: #fff; padding: 16px 16px 15px; min-height: 206px; }}
.card h3 {{ font-size: 14.5px; letter-spacing: -.01em; }}
.card .path {{ margin-top: 4px; font-family: monospace; font-size: 10px; color: #8f7139; }}
.card ul {{ margin-top: 12px; padding-left: 0; list-style: none; }}
.card li {{ font-size: 11px; color: #59635b; padding: 4px 0 4px 12px; position: relative; line-height: 1.45; }}
.card li:before {{ content: ''; position: absolute; left: 0; top: 9px; width: 4px; height: 4px; background: #ad8d4c; border-radius: 50%; }}
.grid6 {{ grid-template-columns: repeat(3, 1fr); }}
.grid6 .card {{ min-height: 150px; }}
.grid6 .card h3 {{ font-size: 13.5px; }}
.grid6 .card li {{ font-size: 10.5px; }}
.loginbar {{ margin: 22px auto 0; width: 560px; border: 1px dashed #c9b98f; background: #fbf7ec; padding: 11px 18px; text-align: center; font-size: 11.5px; color: #6f5730; }}
.legend {{ margin-top: 26px; display: flex; gap: 26px; font-size: 11.5px; color: #59635b; align-items: center; }}
.legend b {{ color: #1a2a20; }}
.k {{ display: inline-block; width: 10px; height: 10px; background: #1a2a20; margin-right: 7px; }}
.k.g {{ background: #b3924f; }}
svg.wires {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }}
</style></head><body>
<div class="head"><div><div class="eyebrow">Arsitektur informasi</div><h1>Peta situs aplikasi</h1></div><div class="sub">Dua area terpisah: halaman publik yang terbuka untuk siapa saja, dan dashboard admin yang hanya dapat diakses setelah login.</div></div>
<div class="panels">
  <div class="panel" style="position:relative">
    <div class="phead"><div class="ptitle">Area publik</div><div class="pkind">Tanpa login</div></div>
    <div class="root">Website TPQ<small>Dapat diakses semua pengunjung</small></div>
    <div class="cards">
      <div class="card"><h3>Beranda</h3><div class="path">/</div><ul><li>Hero &amp; statistik santri</li><li>Tentang TPQ</li><li>Program &amp; kelas</li><li>Alur pendampingan</li><li>Dokumentasi terbaru</li><li>Ajakan mendaftar</li></ul></div>
      <div class="card"><h3>Informasi</h3><div class="path">/informasi</div><ul><li>Galeri dokumentasi</li><li>Lightbox foto</li><li>Pendaftaran santri</li><li>Kontak WhatsApp</li><li>Alamat lokasi</li></ul></div>
      <div class="card"><h3>Profil</h3><div class="path">/profil</div><ul><li>Tim pengajar</li><li>Kelas &amp; jumlah santri</li><li>Ajakan bergabung</li></ul></div>
    </div>
    <svg class="wires"></svg>
  </div>
  <div class="panel dark" style="position:relative">
    <div class="phead"><div class="ptitle">Dashboard admin</div><div class="pkind">Perlu login</div></div>
    <div class="loginbar">Halaman masuk: <b>/login</b> &nbsp;·&nbsp; akun administrator</div>
    <div class="root" style="margin-top:16px">Dashboard Admin<small>Setelah autentikasi berhasil</small></div>
    <div class="cards grid6">
      <div class="card"><h3>Ringkasan</h3><div class="path">/admin/ringkasan</div><ul><li>Statistik data</li><li>Sebaran santri</li><li>Aksi cepat</li></ul></div>
      <div class="card"><h3>Beranda</h3><div class="path">/admin/beranda</div><ul><li>Foto bagian 1 &amp; 2</li><li>Deskripsi halaman</li></ul></div>
      <div class="card"><h3>Informasi</h3><div class="path">/admin/informasi</div><ul><li>Kegiatan</li><li>Kontak &amp; pendaftaran</li></ul></div>
      <div class="card"><h3>Profil</h3><div class="path">/admin/profil</div><ul><li>Pengajar</li><li>Kelas</li></ul></div>
      <div class="card"><h3>Data</h3><div class="path">/admin/data</div><ul><li>Pengajar</li><li>Santri</li><li>Pencarian</li></ul></div>
      <div class="card"><h3>Akun</h3><div class="path">/admin/akun</div><ul><li>Username</li><li>Password</li></ul></div>
    </div>
    <svg class="wires"></svg>
  </div>
</div>
<div class="legend"><span><i class="k"></i><b>Publik</b> — tanpa autentikasi</span><span><i class="k g"></i><b>Admin</b> — wajib login</span><span>Perubahan dari dashboard langsung tercermin pada halaman publik terkait.</span></div>
<script src="sitemap.js"></script>
</body></html>"""

workflow = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 1800px; height: 620px; padding: 56px 74px; }}
.eyebrow {{ font-size: 12px; letter-spacing: .22em; text-transform: uppercase; color: #8f7139; font-weight: 700; }}
h1 {{ margin-top: 10px; font-family: 'Fraunces'; font-size: 40px; letter-spacing: -.025em; font-weight: 600; }}
.sub {{ margin-top: 8px; font-size: 13.5px; color: #59635b; }}
.flow {{ display: flex; align-items: stretch; gap: 0; margin-top: 40px; }}
.step {{ width: 256px; border: 1px solid #ddd5c4; background: #fffdf8; padding: 22px 20px; position: relative; }}
.step:nth-child(even) {{ background: #f2f5f0; }}
.num {{ width: 34px; height: 34px; background: #1a2a20; color: #e9dbb4; display: grid; place-items: center; font-family: 'Fraunces'; font-size: 16px; }}
.step h3 {{ margin-top: 18px; font-size: 16px; letter-spacing: -.01em; }}
.step p {{ margin-top: 8px; font-size: 11.5px; line-height: 1.6; color: #59635b; }}
.arrow {{ width: 38px; display: grid; place-items: center; color: #b3924f; font-size: 24px; }}
.branch {{ margin-top: 34px; display: flex; align-items: center; gap: 14px; border-top: 1px dashed #d8ceb8; padding-top: 24px; }}
.branch .lab {{ font-size: 10px; letter-spacing: .18em; text-transform: uppercase; color: #8f7139; font-weight: 700; }}
.chip {{ border: 1px solid #e0dacb; background: #fff; padding: 10px 14px; font-size: 12px; color: #2c4233; }}
.chip.warn {{ border-color: #e7c9c2; background: #fbf1ee; color: #8a3a2a; }}
.note {{ margin-left: auto; font-size: 11.5px; color: #59635b; }}
</style></head><body>
<div class="eyebrow">Alur kerja pengelola</div><h1>Dari login sampai tampil di website</h1>
<div class="sub">Enam langkah inti yang dipakai pengurus saat memperbarui konten atau data TPQ.</div>
<div class="flow">
  <div class="step"><div class="num">1</div><h3>Masuk</h3><p>Buka <b>/login</b>, isi username dan password administrator.</p></div>
  <div class="arrow">→</div>
  <div class="step"><div class="num">2</div><h3>Pilih menu</h3><p>Gunakan navigasi kiri: Beranda, Informasi, Profil, Data, atau Akun.</p></div>
  <div class="arrow">→</div>
  <div class="step"><div class="num">3</div><h3>Tambah / ubah</h3><p>Isi formulir, unggah foto, atau pilih baris data yang ingin diperbarui.</p></div>
  <div class="arrow">→</div>
  <div class="step"><div class="num">4</div><h3>Simpan</h3><p>Tekan tombol simpan pada formulir. Data langsung disimpan di peramban.</p></div>
  <div class="arrow">→</div>
  <div class="step"><div class="num">5</div><h3>Notifikasi</h3><p>Toast sukses muncul di kanan bawah sebagai konfirmasi.</p></div>
  <div class="arrow">→</div>
  <div class="step"><div class="num">6</div><h3>Tampil</h3><p>Perubahan langsung terlihat di halaman publik tanpa build ulang.</p></div>
</div>
<div class="branch"><span class="lab">Jalur hapus</span><span class="chip">Klik ikon tempat sampah</span><span style="color:#8f7139">→</span><span class="chip warn">Dialog konfirmasi</span><span style="color:#8f7139">→</span><span class="chip">Data dihapus permanen</span><span class="note">Dialog konfirmasi mencegah penghapusan tidak sengaja.</span></div>
</body></html>"""

datamodel = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 1800px; height: 980px; padding: 58px 74px; }}
.eyebrow {{ font-size: 12px; letter-spacing: .22em; text-transform: uppercase; color: #8f7139; font-weight: 700; }}
h1 {{ margin-top: 10px; font-family: 'Fraunces'; font-size: 42px; letter-spacing: -.025em; font-weight: 600; }}
.sub {{ margin-top: 8px; font-size: 13.5px; color: #59635b; max-width: 1000px; line-height: 1.6; }}
.canvas {{ position: relative; margin-top: 34px; height: 700px; }}
.canvas > svg.wires {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; pointer-events: none; }}
.canvas > .card, .canvas > .store, .canvas > .rel, .canvas > .legend {{ z-index: 1; }}
.store {{ position: absolute; left: 600px; top: 250px; width: 600px; height: 210px; border: 2px solid #1a2a20; background: #fffdf8; padding: 22px 26px; }}
.store .tag {{ font-size: 9.5px; letter-spacing: .2em; text-transform: uppercase; color: #8f7139; font-weight: 700; }}
.store h2 {{ margin-top: 6px; font-family: 'Fraunces'; font-size: 28px; letter-spacing: -.02em; }}
.store p {{ margin-top: 10px; font-size: 12px; line-height: 1.7; color: #59635b; }}
.store code {{ font-family: monospace; background: #eef2ee; padding: 2px 6px; color: #2c4233; font-size: 11px; }}
.card {{ position: absolute; width: 278px; border: 1px solid #ddd5c4; background: #fff; padding: 16px 18px; }}
.card h3 {{ font-size: 14px; }}
.card .f {{ margin-top: 9px; font-size: 10.5px; line-height: 1.65; color: #59635b; }}
.card .f b {{ color: #2c4233; font-weight: 600; }}
.card .key {{ display: inline-block; margin-top: 10px; font-size: 9px; letter-spacing: .12em; text-transform: uppercase; color: #8f7139; border: 1px solid #e2d4b5; padding: 2px 6px; }}
.pub {{ border-left: 4px solid #b3924f; }}
.rel {{ position: absolute; font-size: 10px; letter-spacing: .1em; text-transform: uppercase; color: #8f7139; background: #f7f4ec; padding: 2px 6px; }}
svg.wires {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.legend {{ position: absolute; left: 0; bottom: 0; display: flex; gap: 22px; font-size: 11.5px; color: #59635b; }}
.legend i {{ display: inline-block; width: 10px; height: 10px; background: #1a2a20; margin-right: 7px; }}
.legend i.g {{ background: #b3924f; }}
</style></head><body>
<div class="eyebrow">Model data aplikasi</div><h1>Struktur penyimpanan lokal</h1>
<div class="sub">Seluruh data aplikasi disimpan sebagai satu objek JSON di <b>localStorage</b> peramban dengan kunci <b>tpq-data-v3</b>. Tujuh kelompok data berikut saling melengkapi.</div>
<div class="canvas">
  <svg class="wires"></svg>
  <div class="store"><div class="tag">Satu objek · satu perangkat</div><h2>StoreData</h2><p>Disimpan otomatis setiap ada perubahan. Kunci: <code>tpq-data-v3</code><br>Data autentikasi sesi memakai kunci <code>tpq-admin-auth</code>.</p></div>
  <div class="card pub" style="left:0;top:55px"><h3>HomeContent</h3><div class="f"><b>foto_1, foto_2</b> · foto beranda<br><b>deskripsi_1, deskripsi_2</b> · teks</div><span class="key">1 objek</span></div>
  <div class="card pub" style="left:0;top:435px"><h3>Settings</h3><div class="f"><b>whatsapp</b> · nomor kontak<br><b>link_daftar</b> · formulir pendaftaran<br><b>alamat, instagram, facebook, maps_url</b></div><span class="key">1 objek</span></div>
  <div class="card" style="left:1374px;top:55px"><h3>Teachers</h3><div class="f"><b>id, nama, jabatan</b><br><b>ttl, alamat</b><br>Dikelola dari menu Profil / Data.</div><span class="key">daftar</span></div>
  <div class="card" style="left:1374px;top:435px"><h3>Activities</h3><div class="f"><b>id, judul, deskripsi</b><br><b>foto</b> · data URL gambar<br>Dikelola dari menu Informasi.</div><span class="key">daftar</span></div>
  <div class="card" style="left:761px;top:0"><h3>AdminUser</h3><div class="f"><b>username, password</b><br>Dipakai untuk login admin.</div><span class="key">1 objek</span></div>
  <div class="card" style="left:761px;top:530px;width:600px;border-left:4px solid #2c4233"><h3>Classes &nbsp;1 — N&nbsp; Students</h3><div class="f"><b>Classes:</b> id, nama, keterangan &nbsp;·&nbsp; <b>Students:</b> id, nama, ttl, alamat, <b>class_id</b>.<br>Setiap santri menempati tepat satu kelas; menghapus kelas membuat <b>class_id</b> santri menjadi kosong.</div><span class="key">relasi</span></div>
  <div class="rel" style="left:612px;top:588px">relasi kelas–santri</div>
  <div class="legend"><span><i></i>Data inti</span><span><i class="g"></i>Konten publik</span><span>Catatan: data tersimpan per perangkat/browser, bukan di server pusat.</span></div>
</div>
<script src="datamodel.js"></script>
</body></html>"""

pages = {
    "cover": cover,
    "back": back,
    "sitemap": sitemap,
    "workflow": workflow,
    "datamodel": datamodel,
}

sitemap_js = """
document.querySelectorAll('.panel').forEach(panel => {
  const svg = panel.querySelector('svg.wires');
  const sr = svg.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${sr.width} ${sr.height}`);
  const root = panel.querySelector('.root').getBoundingClientRect();
  const sx = root.left - sr.left + root.width / 2;
  const sy = root.bottom - sr.top;
  let paths = '';
  panel.querySelectorAll('.card').forEach(card => {
    const cr = card.getBoundingClientRect();
    const cx = cr.left - sr.left + cr.width / 2;
    const cy = cr.top - sr.top;
    const mid = sy + (cy - sy) * 0.55;
    paths += `<path d="M${sx} ${sy} V${mid} H${cx} V${cy}" />`;
  });
  svg.innerHTML = `<g stroke="#b3924f" stroke-width="2" fill="none">${paths}</g>`;
});
"""

datamodel_js = """
(() => {
  const canvas = document.querySelector('.canvas');
  const svg = canvas.querySelector('svg.wires');
  const sr = svg.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${sr.width} ${sr.height}`);
  const st = canvas.querySelector('.store').getBoundingClientRect();
  const left = st.left - sr.left, right = st.right - sr.left, top = st.top - sr.top, bottom = st.bottom - sr.top;
  const cx = left + st.width / 2, cy = top + st.height / 2;
  let paths = '';
  canvas.querySelectorAll('.card').forEach(card => {
    const r = card.getBoundingClientRect();
    const ccy = r.top - sr.top + r.height / 2;
    if (r.bottom < st.top - 4) {
      paths += `<path d="M${cx} ${top} V${r.bottom - sr.top}" />`;
    } else if (r.top > st.bottom + 4) {
      paths += `<path d="M${cx} ${bottom} V${r.top - sr.top}" />`;
    } else if (r.right < st.left - 4) {
      const mx = r.right - sr.left + 28;
      paths += `<path d="M${left} ${cy} H${mx} V${ccy} H${r.right - sr.left}" />`;
    } else if (r.left > st.right + 4) {
      const mx = r.left - sr.left - 28;
      paths += `<path d="M${right} ${cy} H${mx} V${ccy} H${r.left - sr.left}" />`;
    }
  });
  svg.innerHTML = `<g stroke="#b3924f" stroke-width="2" fill="none">${paths}</g>`;
})();
"""

(SRC / "sitemap.js").write_text(sitemap_js, encoding="utf-8")
(SRC / "datamodel.js").write_text(datamodel_js, encoding="utf-8")

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    for name, html in pages.items():
        path = SRC / f"{name}.html"
        path.write_text(html, encoding="utf-8")
        width, height = (1240, 1754) if name in {"cover", "back"} else (1800, {"sitemap": 1040, "workflow": 620, "datamodel": 980}[name])
        pg = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
        pg.goto(path.as_uri(), wait_until="load")
        pg.evaluate("() => document.fonts.ready.then(() => true)")
        pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / f"{name}.png"), animations="disabled")
        print("rendered", name, width, height)
        pg.close()
    browser.close()
