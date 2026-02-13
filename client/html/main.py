import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

# Répertoires
HTML_ROOT = Path(r"C:\Users\DrAtome\Downloads\imscp.ui\html")
OUTPUT_DIR = HTML_ROOT / "IMAGES"

OUTPUT_DIR.mkdir(exist_ok=True)

async def html_to_png():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Parcours récursif de tous les fichiers HTML
        for html_file in HTML_ROOT.rglob("*.html"):
            # Ignorer le dossier IMAGES
            if "IMAGES" in html_file.parts:
                continue

            category = html_file.parent.name
            output_name = f"{category}_{html_file.stem}.png"
            output_path = OUTPUT_DIR / output_name

            file_url = html_file.resolve().as_uri()

            print(f"📄 {html_file}")
            await page.goto(file_url, wait_until="networkidle")

            # Capture full page
            await page.screenshot(
                path=str(output_path),
                full_page=True
            )

            print(f"🖼️  → {output_path.name}")

        await browser.close()

asyncio.run(html_to_png())

print("\n✅ Conversion terminée (full page)")
