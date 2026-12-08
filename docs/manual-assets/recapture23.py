"""Ambil ulang tangkapan formulir kegiatan agar tombol simpan ikut terlihat."""
import os
from pathlib import Path

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
RAW = ROOT / "docs" / "manual-assets" / "raw"
SCREENS = ROOT / "docs" / "manual-assets" / "screens"
BASE = "http://127.0.0.1:5173"


def annotate(page, specs):
    scroll = page.evaluate("() => ({x: window.scrollX, y: window.scrollY})")
    items = []
    for spec in specs:
        box = spec["locator"].first.bounding_box()
        if not box:
            raise RuntimeError("locator tidak ditemukan")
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
                if (it.pos === 'in-tl') { bx = it.x + 20; by = it.y + 20; }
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


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    ctx = browser.new_context(
        viewport={"width": 1440, "height": 1200},
        device_scale_factor=2,
        reduced_motion="reduce",
        locale="id-ID",
    )
    page = ctx.new_page()
    page.goto(BASE + "/login", wait_until="networkidle")
    page.get_by_text("Isi otomatis", exact=True).click()
    page.locator("button[type=submit]").click()
    page.wait_for_url("**/admin/ringkasan")

    page.goto(BASE + "/admin/activities/create?back=informasi", wait_until="networkidle")
    page.add_style_tag(
        content="::-webkit-scrollbar{width:0!important;height:0!important}html{scrollbar-width:none!important}*{caret-color:transparent!important}"
    )
    page.evaluate("() => document.fonts.ready.then(() => true)")
    page.wait_for_timeout(600)
    page.locator("#judul").fill("Peringatan Maulid Nabi")
    page.locator("#deskripsi").fill(
        "Santri mengikuti pembacaan shalawat dan lomba hafalan surah pendek di aula TPQ."
    )
    page.locator("input[type=file]").first.set_input_files(
        str(ROOT / "public" / "images" / "gallery-1.webp")
    )
    page.wait_for_timeout(900)

    annotate(
        page,
        [
            {"locator": page.locator("#judul"), "n": 1, "pos": "in-tr"},
            {"locator": page.locator("#deskripsi"), "n": 2, "pos": "in-tr"},
            {"locator": page.locator("input[type=file]").first.locator("xpath=../.."), "n": 3, "pos": "in-tl"},
            {"locator": page.get_by_role("button", name="Simpan kegiatan"), "n": 4, "pos": "in-tr"},
        ],
    )
    page.screenshot(path=str(RAW / "23-admin-kegiatan-form.png"), animations="disabled")
    browser.close()

im = Image.open(RAW / "23-admin-kegiatan-form.png").convert("RGB")
im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
im = ImageOps.expand(im, border=2, fill=(214, 208, 194))
dst = SCREENS / "23-admin-kegiatan-form.jpg"
im.save(dst, "JPEG", quality=90, optimize=True, progressive=True, subsampling=1)
print("processed", im.size, round(os.path.getsize(dst) / 1024), "KB")
