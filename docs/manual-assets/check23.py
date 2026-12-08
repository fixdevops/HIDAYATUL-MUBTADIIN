"""Periksa posisi tombol simpan pada formulir kegiatan."""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(r"D:\HIDAYATUL-MUBTADIIN")
BASE = "http://127.0.0.1:5173"

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    ctx = browser.new_context(
        viewport={"width": 1440, "height": 900},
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
    page.locator("#judul").fill("Peringatan Maulid Nabi")
    page.locator("#deskripsi").fill(
        "Santri mengikuti pembacaan shalawat dan lomba hafalan surah pendek di aula TPQ."
    )
    page.locator("input[type=file]").first.set_input_files(
        str(ROOT / "public" / "images" / "gallery-1.webp")
    )
    page.wait_for_timeout(900)

    specs = {
        "judul": page.locator("#judul"),
        "deskripsi": page.locator("#deskripsi"),
        "foto": page.locator("input[type=file]").first.locator("xpath=../.."),
        "simpan": page.get_by_role("button", name="Simpan kegiatan"),
    }
    print("scrollY", page.evaluate("() => window.scrollY"))
    for name, loc in specs.items():
        box = loc.first.bounding_box()
        print(name, box)
    print("doc height", page.evaluate("() => document.documentElement.scrollHeight"))
    browser.close()
