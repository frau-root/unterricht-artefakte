"""Baut Lego4Scrum_Neustadt.pdf aus gen.py (benötigt: pip install playwright && playwright install chromium)."""
import asyncio, pathlib, subprocess, sys
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).parent
subprocess.run([sys.executable, str(HERE / "gen.py")], check=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto((HERE / "lego4scrum.html").as_uri()); await pg.wait_for_timeout(800)
        await pg.pdf(path=str(HERE.parent / "Lego4Scrum_Neustadt.pdf"), prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
