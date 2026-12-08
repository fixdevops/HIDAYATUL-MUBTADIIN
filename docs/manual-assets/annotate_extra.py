import os
from pathlib import Path

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
RAW = ROOT / "docs" / "manual-assets" / "raw"
SCREENS = ROOT / "docs" / "manual-assets" / "screens"
BASE = "http://127.0.0.1:5173"


def goto(page, path):
    page.goto(BASE + path, wait_until="networkidle")
    page.add_style_tag(
        content="::-webkit-scrollbar{width:0!important;height:0!important}html{scrollbar-width:none!important}*{caret-color:transparent!important}"
    )
    page.evaluate("() => document.fonts.ready.then(() => true)")
    page.wait_for_timeout(800)


def annotate(page, specs):
    scroll = page.evaluate("() => ({x: window.scrollX, y: window.scrollY})")
    items = []
    for spec in specs:
        try:
            box = spec["locator"].first.bounding_box()
        except Exception:
            box = None
        if not box:
            raise RuntimeError("missing locator for annotation")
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


def shot(page, name):
    page.screenshot(path=str(RAW / f"{name}.png"), animations="disabled")
    print("captured", name)


def process(name, max_width=1800):
    src = RAW / f"{name}.png"
    im = Image.open(src).convert("RGB")
    if im.width > max_width:
        h = round(im.height * max_width / im.width)
        im = im.resize((max_width, h), Image.LANCZOS)
    im = ImageOps.expand(im, border=2, fill=(214, 208, 194))
    dst = SCREENS / f"{name}.jpg"
    im.save(dst, "JPEG", quality=90, optimize=True, progressive=True, subsampling=1)
    print("processed", name, im.size, round(os.path.getsize(dst) / 1024), "KB")


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    ctx = browser.new_context(
        viewport={"width": 1440, "height": 900},
        device_scale_factor=2,
        reduced_motion="reduce",
        locale="id-ID",
    )
    page = ctx.new_page()

    goto(page, "/")
    annotate(
        page,
        [
            {"locator": page.locator("header nav.hidden"), "n": 1, "pos": "tr"},
            {"locator": page.locator("a.btn-lime").first, "n": 2, "pos": "tr"},
            {"locator": page.locator("dl").first, "n": 3, "pos": "br"},
            {"locator": page.locator("a[aria-label='Hubungi kami lewat WhatsApp']"), "n": 4, "pos": "in-tl"},
        ],
    )
    shot(page, "01-beranda-annot")

    goto(page, "/informasi")
    annotate(
        page,
        [
            {"locator": page.locator("h1"), "n": 1, "pos": "tr"},
            {"locator": page.locator("main button").filter(has=page.locator("img")).first, "n": 2, "pos": "in-tr"},
            {"locator": page.locator("a[aria-label='Hubungi kami lewat WhatsApp']"), "n": 3, "pos": "in-tl"},
        ],
    )
    shot(page, "07-informasi-annot")

    goto(page, "/login")
    annotate(
        page,
        [
            {"locator": page.locator("#username"), "n": 1, "pos": "tr"},
            {"locator": page.locator("#password"), "n": 2, "pos": "tr"},
            {"locator": page.locator("button[type=submit]"), "n": 3, "pos": "tr"},
            {"locator": page.get_by_text("Akun demo", exact=True), "n": 4, "pos": "tr"},
        ],
    )
    shot(page, "14-login-annot")

    browser.close()

for name in ("01-beranda-annot", "07-informasi-annot", "14-login-annot"):
    process(name)
