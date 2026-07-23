import asyncio
import json
import subprocess
from pathlib import Path

from src.extractors.fetch_page import fetch_page
from src.extractors.extract_dom import extract_dom
from src.extractors.extract_ax import extract_ax


OUTPUT_DIR = Path("outputs")


async def main():

    url = "https://example.com"

    playwright, browser, page = await fetch_page(url)

    try:

        # ---------------- DOM ----------------

        dom = await extract_dom(page)

        dom_path = OUTPUT_DIR / "dom" / "page.html"
        dom_path.parent.mkdir(parents=True, exist_ok=True)
        dom_path.write_text(dom, encoding="utf-8")

        # ---------------- AX TREE ----------------

        ax = await extract_ax(page)

        ax_path = OUTPUT_DIR / "ax" / "page.json"
        ax_path.parent.mkdir(parents=True, exist_ok=True)
        ax_path.write_text(
            json.dumps(ax, indent=2),
            encoding="utf-8"
        )

        # ---------------- D2SNAP ----------------

        d2snap_path = OUTPUT_DIR / "d2snap" / "page.html"
        d2snap_path.parent.mkdir(parents=True, exist_ok=True)

        subprocess.run(
            [
                "node",
                "src/node/d2snap_runner.mjs",
                str(dom_path),
                str(d2snap_path),
            ],
            check=True,
        )

        print("✓ DOM saved")
        print("✓ AX Tree saved")
        print("✓ D2Snap saved")

    finally:
        await browser.close()
        await playwright.stop()


if __name__ == "__main__":
    asyncio.run(main())