-- ============================================================
-- Schema Supabase untuk TPQ Hidayatul Mubtadiin
-- Jalankan seluruh file ini di SQL Editor Supabase.
-- ============================================================

-- ── Tabel settings ─────────────────────────────────────────
create table if not exists settings (
  id            int primary key default 1,
  whatsapp      text not null default '',
  link_daftar   text not null default '',
  alamat        text not null default '',
  instagram     text not null default '',
  facebook      text not null default '',
  maps_url      text not null default ''
);

-- Pastikan hanya ada satu baris
alter table settings add constraint settings_one_row check (id = 1);

-- ── Tabel home_content ─────────────────────────────────────
create table if not exists home_content (
  id          int primary key default 1,
  foto_1      text not null default '/images/hero.webp',
  deskripsi_1 text not null default '',
  foto_2      text not null default '/images/about.webp',
  deskripsi_2 text not null default ''
);

alter table home_content add constraint home_content_one_row check (id = 1);

-- ── Tabel admin_users ──────────────────────────────────────
create table if not exists admin_users (
  id       int primary key default 1,
  username text not null default 'admin',
  password text not null default 'admin12345'
);

alter table admin_users add constraint admin_users_one_row check (id = 1);

-- ── Tabel classes ──────────────────────────────────────────
create table if not exists classes (
  id          serial primary key,
  nama        text not null,
  keterangan  text
);

-- ── Tabel teachers ─────────────────────────────────────────
create table if not exists teachers (
  id       serial primary key,
  nama     text not null,
  jabatan  text,
  ttl      text,
  alamat   text
);

-- ── Tabel students ─────────────────────────────────────────
create table if not exists students (
  id        serial primary key,
  nama      text not null,
  ttl       text,
  alamat    text,
  class_id  int references classes(id) on delete set null
);

-- ── Tabel activities ───────────────────────────────────────
create table if not exists activities (
  id        serial primary key,
  judul     text not null,
  deskripsi text,
  foto      text
);

-- ============================================================
-- Row Level Security (RLS)
-- Semua tabel: publik bisa baca; hanya service role yang bisa
-- menulis — gunakan anon key hanya untuk baca dari frontend.
-- Jika frontend perlu menulis langsung, aktifkan policy insert/
-- update/delete untuk role anon (aman untuk proyek internal).
-- ============================================================

alter table settings     enable row level security;
alter table home_content enable row level security;
alter table admin_users  enable row level security;
alter table classes      enable row level security;
alter table teachers     enable row level security;
alter table students     enable row level security;
alter table activities   enable row level security;

-- Policy: semua orang bisa baca
create policy "public read settings"      on settings     for select using (true);
create policy "public read home_content"  on home_content for select using (true);
create policy "public read classes"       on classes      for select using (true);
create policy "public read teachers"      on teachers     for select using (true);
create policy "public read students"      on students     for select using (true);
create policy "public read activities"    on activities   for select using (true);

-- Policy: semua orang bisa tulis (cocok untuk proyek internal / intranet)
-- Hapus baris ini jika ingin membatasi penulisan ke authenticated user saja.
create policy "public write settings"     on settings     for all using (true) with check (true);
create policy "public write home_content" on home_content for all using (true) with check (true);
create policy "public write admin_users"  on admin_users  for all using (true) with check (true);
create policy "public write classes"      on classes      for all using (true) with check (true);
create policy "public write teachers"     on teachers     for all using (true) with check (true);
create policy "public write students"     on students     for all using (true) with check (true);
create policy "public write activities"   on activities   for all using (true) with check (true);

-- ============================================================
-- Data awal (seed)
-- ============================================================

insert into settings (id, whatsapp, link_daftar, alamat, instagram, facebook, maps_url)
values (
  1,
  '0895xxxxxxxx',
  'https://forms.gle/ganti-link-ini',
  'Jl. Sutodongso, Desa Tlogohaji (RT 03 / RW 01), Kecamatan Sumberrejo, Bojonegoro',
  'TPQ Hidayatul Mubtadi''in',
  'TPQ HIDAYATUL MUBTADI''IEN',
  'https://maps.google.com/?q=Tlogohaji+Sumberrejo+Bojonegoro'
)
on conflict (id) do nothing;

insert into home_content (id, foto_1, deskripsi_1, foto_2, deskripsi_2)
values (
  1,
  '/images/hero.webp',
  'TPQ Hidayatul Mubtadiin membimbing santri membaca Al-Qur''an dengan suasana yang hangat, tertib, dan penuh perhatian.',
  '/images/about.webp',
  'Kami percaya belajar Al-Qur''an bukan hanya tentang huruf dan hukum bacaan, tetapi juga tentang adab, kesabaran, dan kebiasaan baik.'
)
on conflict (id) do nothing;

insert into admin_users (id, username, password)
values (1, 'admin', 'admin12345')
on conflict (id) do nothing;

insert into classes (nama, keterangan) values
  ('Kelas 1', 'Pengenalan huruf hijaiyah dan makhraj dasar.'),
  ('Kelas 2', 'Iqra 1–2 dengan pembiasaan membaca harian.'),
  ('Kelas 3', 'Iqra 3–4, latihan kelancaran dan tartil.'),
  ('Kelas 4', 'Iqra 5–6 menuju Al-Qur''an.'),
  ('Kelas 5', 'Al-Qur''an dan tajwid dasar.'),
  ('Kelas 6', 'Tahfiz juz 30 dan muhadharah.');

insert into teachers (nama, jabatan, ttl, alamat) values
  ('Weny Dwi Martina', 'Ustadzah', 'Bojonegoro, 12 Mei 1992',   'Tlogohaji, Sumberrejo'),
  ('Supiah',           'Ustadzah', 'Bojonegoro, 3 Februari 1990','Sumberrejo, Bojonegoro'),
  ('Dian Mulyani',     'Ustadzah', 'Tuban, 21 Agustus 1995',    'Tlogohaji, Sumberrejo'),
  ('Agus Prianto',     'Ustadz',   'Bojonegoro, 17 Oktober 1988','Sendangrejo, Sumberrejo'),
  ('Rustiningsih',     'Ustadzah', 'Lamongan, 9 Juni 1993',     'Tlogohaji, Sumberrejo');

insert into activities (judul, deskripsi, foto) values
  ('Belajar bersama di kelas',    'Suasana santri mengikuti pembelajaran hari ini dengan tertib dan gembira.',      '/images/gallery-1.webp'),
  ('Praktik membaca Al-Qur''an',  'Santri bergiliran membaca di depan ustadzah untuk melatih kelancaran dan tartil.','/images/gallery-3.webp'),
  ('Kegiatan pembiasaan adab',    'Adab sebelum dan sesudah belajar ditumbuhkan sebagai kebiasaan sehari-hari.',     '/images/gallery-2.webp'),
  ('Bimbingan ustadzah',          'Pendampingan personal untuk santri yang membutuhkan perhatian lebih.',            '/images/about.webp');
