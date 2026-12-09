import { chromium } from 'playwright';
import { mkdirSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dir = dirname(fileURLToPath(import.meta.url));
const OUT   = join(__dir, '..', 'docs', 'screenshots');
mkdirSync(OUT, { recursive: true });

const BASE = 'http://127.0.0.1:5174';

const browser = await chromium.launch({ headless: true });
const ctx     = await browser.newContext({ viewport: { width: 1440, height: 900 } });
const page    = await ctx.newPage();

async function ss(name, fn) {
    try {
        await fn();
        await page.waitForTimeout(1200);
        const path = join(OUT, `${name}.png`);
        await page.screenshot({ path, fullPage: true });
        console.log(`✅  ${name}.png`);
    } catch (e) {
        console.error(`❌  ${name}: ${e.message}`);
    }
}

// ── Publik ───────────────────────────────────────────────────────
await ss('01-beranda', async () => {
    await page.goto(BASE + '/', { waitUntil: 'networkidle' });
});

await ss('02-beranda-tentang', async () => {
    await page.goto(BASE + '/', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, 700));
    await page.waitForTimeout(500);
});

await ss('03-beranda-kelas', async () => {
    await page.goto(BASE + '/', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, 1500));
    await page.waitForTimeout(500);
});

await ss('04-beranda-footer', async () => {
    await page.goto(BASE + '/', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);
});

await ss('05-informasi', async () => {
    await page.goto(BASE + '/informasi', { waitUntil: 'networkidle' });
});

await ss('06-informasi-daftar', async () => {
    await page.goto(BASE + '/informasi', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);
});

await ss('07-profil', async () => {
    await page.goto(BASE + '/profil', { waitUntil: 'networkidle' });
});

await ss('08-profil-kelas', async () => {
    await page.goto(BASE + '/profil', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, 700));
    await page.waitForTimeout(500);
});

await ss('09-login', async () => {
    await page.goto(BASE + '/login', { waitUntil: 'networkidle' });
});

// ── Login ────────────────────────────────────────────────────────
await page.goto(BASE + '/login', { waitUntil: 'networkidle' });
await page.fill('#username', 'admin');
await page.fill('#password', 'admin12345');

await ss('10-login-terisi', async () => {
    // sudah terisi dari atas
});

await page.click('button[type="submit"]');
await page.waitForURL('**/admin/**', { timeout: 10000 });
await page.waitForTimeout(1500);

// ── Admin ────────────────────────────────────────────────────────
await ss('11-admin-ringkasan', async () => {
    await page.goto(BASE + '/admin/ringkasan', { waitUntil: 'networkidle' });
});

await ss('12-admin-ringkasan-bawah', async () => {
    await page.goto(BASE + '/admin/ringkasan', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);
});

await ss('13-admin-beranda', async () => {
    await page.goto(BASE + '/admin/beranda', { waitUntil: 'networkidle' });
});

await ss('14-admin-informasi', async () => {
    await page.goto(BASE + '/admin/informasi', { waitUntil: 'networkidle' });
});

await ss('15-admin-informasi-pengaturan', async () => {
    await page.goto(BASE + '/admin/informasi', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);
});

await ss('16-admin-profil', async () => {
    await page.goto(BASE + '/admin/profil', { waitUntil: 'networkidle' });
});

await ss('17-admin-profil-kelas', async () => {
    await page.goto(BASE + '/admin/profil', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(500);
});

await ss('18-admin-data', async () => {
    await page.goto(BASE + '/admin/data', { waitUntil: 'networkidle' });
});

await ss('19-admin-data-santri', async () => {
    await page.goto(BASE + '/admin/data', { waitUntil: 'networkidle' });
    await page.evaluate(() => window.scrollTo(0, 700));
    await page.waitForTimeout(500);
});

await ss('20-admin-akun', async () => {
    await page.goto(BASE + '/admin/akun', { waitUntil: 'networkidle' });
});

// ── Form tambah ──────────────────────────────────────────────────
await ss('21-form-tambah-pengajar', async () => {
    await page.goto(BASE + '/admin/teachers/create?back=profil', { waitUntil: 'networkidle' });
});

await ss('22-form-tambah-santri', async () => {
    await page.goto(BASE + '/admin/students/create?back=data', { waitUntil: 'networkidle' });
});

await ss('23-form-tambah-kegiatan', async () => {
    await page.goto(BASE + '/admin/activities/create?back=informasi', { waitUntil: 'networkidle' });
});

// ── Sidebar mobile ───────────────────────────────────────────────
const mobile = await browser.newContext({ viewport: { width: 390, height: 844 } });
const mpage  = await mobile.newPage();

await mpage.goto(BASE + '/', { waitUntil: 'networkidle' });
await mpage.waitForTimeout(1000);
await mpage.screenshot({ path: join(OUT, '24-mobile-beranda.png'), fullPage: false });
console.log('✅  24-mobile-beranda.png');

await mpage.goto(BASE + '/login', { waitUntil: 'networkidle' });
await mpage.screenshot({ path: join(OUT, '25-mobile-login.png'), fullPage: false });
console.log('✅  25-mobile-login.png');

await mpage.fill('#username', 'admin');
await mpage.fill('#password', 'admin12345');
await mpage.click('button[type="submit"]');
await mpage.waitForURL('**/admin/**', { timeout: 10000 });
await mpage.waitForTimeout(1500);
await mpage.screenshot({ path: join(OUT, '26-mobile-admin.png'), fullPage: false });
console.log('✅  26-mobile-admin.png');

// Buka sidebar mobile
await mpage.click('button[aria-label="Buka menu"]');
await mpage.waitForTimeout(600);
await mpage.screenshot({ path: join(OUT, '27-mobile-sidebar.png'), fullPage: false });
console.log('✅  27-mobile-sidebar.png');

await browser.close();
await mobile.close();

console.log(`\nSelesai. Semua screenshot tersimpan di: ${OUT}`);
