import json
import os
import shutil
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
ASSETS = ROOT / "docs" / "manual-assets"
RAW = ASSETS / "raw"
SCREENS = ASSETS / "screens"
BASE = "http://127.0.0.1:5173"

for folder in (RAW, SCREENS):
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True, exist_ok=True)

ANNOTATIONS = {}


def shot(page, name, full_page=False, clip=None):
    out = RAW / f"{name}.png"
    page.evaluate("() => document.fonts.ready.then(() => true)")
    page.wait_for_timeout(350)
    page.screenshot(path=str(out), full_page=full_page, clip=clip, animations="disabled")
    print("captured", name)


def clean_scrollbars(page):
    page.add_style_tag(
        content="""
        ::-webkit-scrollbar { width: 0 !important; height: 0 !important; }
        html { scrollbar-width: none !important; }
        * { caret-color: transparent !important; }
        """
    )


def goto(page, path, wait=700):
    page.goto(BASE + path, wait_until="networkidle")
    clean_scrollbars(page)
    page.evaluate("() => document.fonts.ready.then(() => true)")
    page.wait_for_timeout(wait)


def scroll_to(page, locator, offset=110):
    locator.scroll_into_view_if_needed()
    page.wait_for_timeout(250)
    box = locator.bounding_box()
    if box:
        page.evaluate("(dy) => window.scrollBy(0, dy)", box["y"] - offset)
        page.wait_for_timeout(450)


def annotate(page, specs):
    """specs: list of dicts {locator, n, pos}. Draw boxes/badges before shot."""
    scroll = page.evaluate("() => ({x: window.scrollX, y: window.scrollY})")
    items = []
    for spec in specs:
        try:
            box = spec["locator"].first.bounding_box()
        except Exception:
            box = None
        if not box:
            continue
        items.append(
            {
                "x": box["x"] + scroll["x"],
                "y": box["y"] + scroll["y"],
                "w": box["width"],
                "h": box["height"],
                "n": spec["n"],
                "pos": spec.get("pos", "tl"),
            }
        )
    page.evaluate(
        """
        (items) => {
            document.getElementById('manual-annotations')?.remove();
            const layer = document.createElement('div');
            layer.id = 'manual-annotations';
            layer.style.cssText = 'position:absolute;left:0;top:0;width:0;height:0;z-index:2147483647;pointer-events:none;';
            for (const it of items) {
                const box = document.createElement('div');
                box.style.cssText = `position:absolute;left:${it.x}px;top:${it.y}px;width:${it.w}px;height:${it.h}px;border:2px solid #B6402F;border-radius:7px;background:rgba(182,64,47,0.055);box-shadow:0 0 0 1px rgba(255,255,255,0.55);`;
                const badge = document.createElement('div');
                badge.textContent = String(it.n);
                let bx = it.x, by = it.y, tx = '-50%', ty = '-50%';
                if (it.pos === 'tr') { bx = it.x + it.w; }
                if (it.pos === 'bl') { by = it.y + it.h; }
                if (it.pos === 'br') { bx = it.x + it.w; by = it.y + it.h; }
                if (it.pos === 'in-tl') { bx = it.x + 20; by = it.y + 20; tx = '-50%'; ty = '-50%'; }
                if (it.pos === 'in-tr') { bx = it.x + it.w - 20; by = it.y + 20; }
                if (it.pos === 'in-bl') { bx = it.x + 20; by = it.y + it.h - 20; }
                if (it.pos === 'in-br') { bx = it.x + it.w - 20; by = it.y + it.h - 20; }
                badge.style.cssText = `position:absolute;left:${bx}px;top:${by}px;transform:translate(${tx},${ty});width:30px;height:30px;border-radius:50%;background:#B6402F;color:#fff;font:700 15px/30px 'Segoe UI',sans-serif;text-align:center;box-shadow:0 0 0 3px rgba(255,255,255,0.92),0 2px 6px rgba(0,0,0,0.25);`;
                layer.appendChild(box);
                layer.appendChild(badge);
            }
            document.body.appendChild(layer);
        }
        """,
        items,
    )
    return [it["n"] for it in items]


def clear_annotations(page):
    page.evaluate("() => document.getElementById('manual-annotations')?.remove()")


def process(name, max_width=1800, border=True, quality=90):
    src = RAW / f"{name}.png"
    im = Image.open(src).convert("RGB")
    if im.width > max_width:
        h = round(im.height * max_width / im.width)
        im = im.resize((max_width, h), Image.LANCZOS)
    if border:
        from PIL import ImageOps

        im = ImageOps.expand(im, border=2, fill=(214, 208, 194))
    dst = SCREENS / f"{name}.jpg"
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True, subsampling=1)
    print("processed", name, im.size, round(os.path.getsize(dst) / 1024), "KB")


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    context = browser.new_context(
        viewport={"width": 1440, "height": 900},
        device_scale_factor=2,
        reduced_motion="reduce",
        locale="id-ID",
    )
    page = context.new_page()

    # ---------- PUBLIC ----------
    goto(page, "/", wait=900)
    shot(page, "01-beranda")

    scroll_to(page, page.locator("h2", has_text="Ruang tumbuh yang hangat"), 110)
    shot(page, "02-beranda-tentang")

    scroll_to(page, page.locator("h2", has_text="Satu langkah kecil"), 110)
    shot(page, "03-beranda-kelas")

    scroll_to(page, page.locator("h2", has_text="Keseharian di kelas kami"), 120)
    shot(page, "04-beranda-galeri")

    scroll_to(page, page.locator("h2", has_text="Penerimaan santri baru"), 160)
    shot(page, "05-beranda-daftar")

    scroll_to(page, page.locator("footer"), 80)
    shot(page, "06-footer")

    goto(page, "/informasi")
    shot(page, "07-informasi-atas")
    scroll_to(page, page.locator("h1", has_text="Dokumentasi kegiatan"), 10)
    page.evaluate("() => window.scrollBy(0, 360)")
    page.wait_for_timeout(300)
    shot(page, "08-informasi-galeri")

    page.locator("main button").filter(has=page.locator("img")).first.click()
    page.wait_for_timeout(700)
    shot(page, "09-informasi-lightbox")
    clear_annotations(page)
    page.keyboard.press("Escape")
    page.wait_for_timeout(400)

    scroll_to(page, page.locator("#pendaftaran"), 100)
    shot(page, "10-informasi-daftar")

    goto(page, "/profil")
    shot(page, "11-profil-atas")
    scroll_to(page, page.locator("h2", has_text="Kelas yang sedang berjalan"), 110)
    shot(page, "12-profil-kelas")
    scroll_to(page, page.get_by_text("Ingin bergabung dengan kelas kami?", exact=True), 160)
    shot(page, "13-profil-cta")

    goto(page, "/login")
    shot(page, "14-login")

    page.locator("#username").fill("admin")
    page.locator("#password").fill("password-salah")
    page.locator("button[type=submit]").click()
    page.wait_for_timeout(800)
    shot(page, "15-login-error")

    page.get_by_text("Isi otomatis", exact=True).click()
    page.wait_for_timeout(200)
    shot(page, "16-login-terisi")
    page.locator("button[type=submit]").click()
    page.wait_for_url("**/admin/ringkasan")
    page.wait_for_timeout(900)

    # ---------- ADMIN ----------
    goto(page, "/admin/ringkasan")
    ann = annotate(
        page,
        [
            {"locator": page.locator("aside"), "n": 1, "pos": "in-tr"},
            {"locator": page.locator("main section").nth(1), "n": 2, "pos": "in-tr"},
            {"locator": page.locator("main section").nth(2), "n": 3, "pos": "in-tr"},
            {"locator": page.locator("main section").nth(3), "n": 4, "pos": "in-tr"},
        ],
    )
    ANNOTATIONS["17-admin-ringkasan"] = ["Navigasi admin", "Kartu sapaan", "Kartu statistik", "Sebaran santri"]
    shot(page, "17-admin-ringkasan")
    clear_annotations(page)

    scroll_to(page, page.get_by_text("Kegiatan terbaru", exact=True), 130)
    shot(page, "18-admin-ringkasan-bawah")

    goto(page, "/admin/beranda")
    shot(page, "19-admin-beranda")
    ann = annotate(
        page,
        [
            {"locator": page.locator("#home-desc-1-foto").locator("xpath=../.."), "n": 1, "pos": "in-tl"},
            {"locator": page.locator("#home-desc-1"), "n": 2, "pos": "in-tr"},
            {"locator": page.locator("button[type=submit]"), "n": 3, "pos": "in-tr"},
        ],
    )
    ANNOTATIONS["20-admin-beranda-annot"] = ["Area unggah foto", "Kolom deskripsi", "Tombol simpan"]
    shot(page, "20-admin-beranda-annot")
    clear_annotations(page)

    goto(page, "/admin/informasi")
    shot(page, "21-admin-informasi")
    scroll_to(page, page.get_by_text("Pendaftaran & kontak", exact=True), 150)
    shot(page, "22-admin-informasi-pengaturan")

    goto(page, "/admin/activities/create?back=informasi")
    page.locator("#judul").fill("Peringatan Maulid Nabi")
    page.locator("#deskripsi").fill(
        "Santri mengikuti pembacaan shalawat dan lomba hafalan surah pendek di aula TPQ."
    )
    file_input = page.locator("input[type=file]").first
    file_input.set_input_files(str(ROOT / "public" / "images" / "gallery-1.webp"))
    page.wait_for_timeout(900)
    ann = annotate(
        page,
        [
            {"locator": page.locator("#judul"), "n": 1, "pos": "in-tr"},
            {"locator": page.locator("#deskripsi"), "n": 2, "pos": "in-tr"},
            {"locator": page.locator("input[type=file]").first.locator("xpath=../.."), "n": 3, "pos": "in-tl"},
            {"locator": page.get_by_role("button", name="Simpan kegiatan"), "n": 4, "pos": "in-tr"},
        ],
    )
    ANNOTATIONS["23-admin-kegiatan-form"] = ["Judul kegiatan", "Deskripsi", "Unggah foto", "Tombol simpan"]
    shot(page, "23-admin-kegiatan-form")
    clear_annotations(page)

    goto(page, "/admin/activities/1/edit?back=informasi")
    shot(page, "24-admin-kegiatan-edit")

    goto(page, "/admin/profil")
    shot(page, "25-admin-profil")
    scroll_to(page, page.locator("#kelas"), 100)
    shot(page, "26-admin-profil-kelas")

    goto(page, "/admin/teachers/create?back=profil")
    shot(page, "27-admin-pengajar-form")

    goto(page, "/admin/data")
    shot(page, "28-admin-data")
    page.locator("input[aria-label='Cari data']").fill("Ahmad")
    page.wait_for_timeout(500)
    ann = annotate(
        page,
        [
            {"locator": page.locator("input[aria-label='Cari data']"), "n": 1, "pos": "in-tr"},
            {"locator": page.locator(".chip").first, "n": 2, "pos": "in-tr"},
        ],
    )
    ANNOTATIONS["29-admin-data-cari"] = ["Kolom pencarian", "Jumlah hasil"]
    shot(page, "29-admin-data-cari")
    clear_annotations(page)

    goto(page, "/admin/students/create?back=data")
    page.locator("#nama").fill("Ahmad Fauzan")
    page.locator("#ttl").fill("Bojonegoro, 12 Maret 2016")
    page.locator("#alamat").fill("Tlogohaji, Sumberrejo")
    page.locator("#class_id").select_option("1")
    shot(page, "30-admin-santri-form")

    goto(page, "/admin/akun")
    shot(page, "31-admin-akun")

    goto(page, "/admin/data")
    page.locator("tbody button[aria-label='Hapus']").first.click()
    page.wait_for_timeout(600)
    shot(page, "32-konfirmasi-hapus")
    page.get_by_role("button", name="Batal").click()
    page.wait_for_timeout(400)

    goto(page, "/admin/informasi")
    page.get_by_role("button", name="Simpan pengaturan").click()
    page.wait_for_timeout(500)
    shot(page, "33-notifikasi-sukses")

    # element crops
    goto(page, "/admin/ringkasan")
    page.locator("aside").screenshot(path=str(RAW / "34-sidebar.png"), animations="disabled")
    print("captured 34-sidebar")
    goto(page, "/admin/data")
    page.locator(".admin-card").nth(1).screenshot(path=str(RAW / "35-tabel-aksi.png"), animations="disabled")
    print("captured 35-tabel-aksi")

    # ---------- MOBILE ----------
    mobile = browser.new_context(
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
        is_mobile=True,
        has_touch=True,
        reduced_motion="reduce",
        locale="id-ID",
    )
    m = mobile.new_page()
    goto(m, "/", wait=900)
    shot(m, "36-mobile-beranda")
    m.get_by_role("button", name="Buka menu").click()
    m.wait_for_timeout(600)
    shot(m, "37-mobile-menu")
    goto(m, "/informasi")
    shot(m, "38-mobile-informasi")
    goto(m, "/profil")
    shot(m, "39-mobile-profil")

    # logged-in mobile context
    storage = context.storage_state()
    mobile2 = browser.new_context(
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
        is_mobile=True,
        has_touch=True,
        reduced_motion="reduce",
        locale="id-ID",
        storage_state=storage,
    )
    m2 = mobile2.new_page()
    goto(m2, "/admin/ringkasan", wait=900)
    shot(m2, "40-mobile-admin")
    m2.get_by_role("button", name="Buka menu").click()
    m2.wait_for_timeout(600)
    shot(m2, "41-mobile-admin-menu")

    browser.close()

# process all images
for path in sorted(RAW.glob("*.png")):
    name = path.stem
    if name in {"34-sidebar"}:
        process(name, max_width=600, quality=92)
    elif name.startswith(("36-mobile", "37-mobile", "38-mobile", "39-mobile", "40-mobile", "41-mobile")):
        process(name, max_width=780, quality=90)
    elif name == "35-tabel-aksi":
        process(name, max_width=1500, quality=90)
    else:
        process(name)

(ASSETS / "annotations.json").write_text(json.dumps(ANNOTATIONS, ensure_ascii=False, indent=2), encoding="utf-8")
print("done")
