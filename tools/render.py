"""Render pins/src/<id>.html -> pins/<id>.png (1000x1500). Usage: python3 tools/render.py 004 005"""
import sys, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
    for pid in sys.argv[1:]:
        pg.goto((root / f'pins/src/{pid}.html').as_uri()); pg.wait_for_timeout(600)
        pg.locator('.pin').first.screenshot(path=str(root / f'pins/{pid}.png'))
        print('rendered', pid)
