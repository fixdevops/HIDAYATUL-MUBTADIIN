const url = 'https://kkgipxeaqnkbivlrttpo.supabase.co';
const key = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtrZ2lweGVhcW5rYml2bHJ0dHBvIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTY3NDQxNTUsImV4cCI6MjExMjMyMDE1NX0.Js-vVZ9sjmlwH7VuW4vNJppfnYp7o6Qe4hOGiw31Qic';
const h = {
    'apikey': key,
    'Authorization': 'Bearer ' + key,
    'Content-Type': 'application/json',
    'Prefer': 'return=representation',
};

async function req(method, path, body) {
    const r = await fetch(url + '/rest/v1' + path, {
        method,
        headers: h,
        body: body ? JSON.stringify(body) : undefined,
    });
    const text = await r.text();
    return { ok: r.ok, status: r.status, data: text ? JSON.parse(text) : null };
}

function log(ok, label, extra = '') {
    const icon = ok ? '✅' : '❌';
    console.log(`  ${icon}  ${label}${extra ? ' — ' + extra : ''}`);
}

console.log('\n── READ semua tabel ──────────────────────');
for (const t of ['settings', 'home_content', 'admin_users', 'classes', 'teachers', 'students', 'activities']) {
    const r = await req('GET', `/${t}?select=*`);
    const count = Array.isArray(r.data) ? r.data.length : '?';
    log(r.ok, `GET /${t}`, `${count} baris`);
}

console.log('\n── CREATE teacher ────────────────────────');
let r = await req('POST', '/teachers?select=*', {
    nama: 'Test Pengajar',
    jabatan: 'Ustadz',
    ttl: 'Bojonegoro, 1 Januari 2000',
    alamat: 'Tlogohaji, Sumberrejo',
});
const testId = r.data?.[0]?.id;
log(r.ok, `POST /teachers`, `id=${testId}`);

console.log('\n── UPDATE teacher ────────────────────────');
r = await req('PATCH', `/teachers?id=eq.${testId}`, { jabatan: 'Ustadz Updated' });
log(r.ok, `PATCH /teachers id=${testId}`);

console.log('\n── DELETE teacher ────────────────────────');
r = await req('DELETE', `/teachers?id=eq.${testId}`);
log(r.ok, `DELETE /teachers id=${testId}`);

console.log('\n── CREATE santri ─────────────────────────');
r = await req('POST', '/students?select=*', {
    nama: 'Test Santri',
    ttl: 'Bojonegoro, 1 Januari 2015',
    alamat: 'Tlogohaji, Sumberrejo',
    class_id: 1,
});
const studentId = r.data?.[0]?.id;
log(r.ok, `POST /students`, `id=${studentId}`);

console.log('\n── UPDATE santri ─────────────────────────');
r = await req('PATCH', `/students?id=eq.${studentId}`, { class_id: 2 });
log(r.ok, `PATCH /students id=${studentId}`, `pindah ke kelas 2`);

console.log('\n── DELETE santri ─────────────────────────');
r = await req('DELETE', `/students?id=eq.${studentId}`);
log(r.ok, `DELETE /students id=${studentId}`);

console.log('\n── UPSERT settings ───────────────────────');
r = await req('PATCH', '/settings?id=eq.1', {
    whatsapp: '0895xxxxxxxx',
    link_daftar: 'https://forms.gle/ganti-link-ini',
    alamat: 'Jl. Sutodongso, Desa Tlogohaji, Sumberrejo, Bojonegoro',
    instagram: "TPQ Hidayatul Mubtadi'in",
    facebook: "TPQ HIDAYATUL MUBTADI'IEN",
    maps_url: 'https://maps.google.com/?q=Tlogohaji+Sumberrejo+Bojonegoro',
});
log(r.ok, `UPDATE /settings`, `status=${r.status}`);

console.log('\n── UPSERT home_content ───────────────────');
r = await req('PATCH', '/home_content?id=eq.1', {
    foto_1: '/images/hero.webp',
    deskripsi_1: "TPQ Hidayatul Mubtadiin membimbing santri membaca Al-Qur'an.",
    foto_2: '/images/about.webp',
    deskripsi_2: 'Kami percaya belajar bukan hanya tentang huruf, tetapi tentang adab.',
});
log(r.ok, `UPDATE /home_content`, `status=${r.status}`);

console.log('\n── UPSERT admin_users ────────────────────');
r = await req('PATCH', '/admin_users?id=eq.1', {
    username: 'admin',
    password: 'admin12345',
});
log(r.ok, `UPDATE /admin_users`, `status=${r.status}`);

console.log('\n── LOGIN check ───────────────────────────');
r = await req('GET', '/admin_users?select=username,password&id=eq.1');
const u = r.data?.[0];
const loginOk = u?.username === 'admin' && u?.password === 'admin12345';
log(loginOk, `Login admin`, `username=${u?.username}`);

console.log('\n─────────────────────────────────────────');
console.log('  Semua test selesai.\n');
