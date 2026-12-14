"""Build feed.xml (RSS for Pinterest auto-publish) from data/pins.json. Only status 'published' items."""
import json, pathlib, html
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta
root = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://3205001-arch.github.io/klila-pins/'
pins = [p for p in json.load(open(root/'data/pins.json', encoding='utf-8')) if p['status'] == 'published']
pins.sort(key=lambda p: p['id'], reverse=True)
items = []
for p in pins[:100]:
    img = BASE + f"pins/{p['id']}.png"
    d = datetime.fromisoformat(p['date']).replace(hour=8, tzinfo=timezone(timedelta(hours=2)))
    e = lambda s: html.escape(s, quote=True)
    items.append(f"""  <item>
    <title>{e(p['title'])}</title>
    <link>{e(p['link'])}</link>
    <guid isPermaLink="false">klila-pin-{p['id']}</guid>
    <pubDate>{format_datetime(d)}</pubDate>
    <description>{e(p['description'])}</description>
    <enclosure url="{img}" type="image/png" length="0"/>
    <media:content url="{img}" medium="image" type="image/png" width="1000" height="1500"/>
  </item>""")
xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>קלילה - רעיונות לארוחות, נשנושים וטיפים</title>
  <link>https://myklila.com</link>
  <description>רעיונות קלילים לאוכל, עוגות לשבת וטיפים להתמדה מבית קלילה</description>
  <language>he</language>
{chr(10).join(items)}
</channel>
</rss>
"""
(root/'feed.xml').write_text(xml, encoding='utf-8'); print(len(items), 'items')
