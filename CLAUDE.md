# KLILA Pinterest Manager

Repo that powers organic Pinterest marketing for the Kalila (קלילה) app, https://myklila.com.
Owner: Malki Weiss. All communication with her in Hebrew. Work cheaply (she has limited credits): no subagents, few tool calls.

## How publishing works
GitHub Pages serves this repo at https://3205001-arch.github.io/klila-pins/.
Pinterest (business account, Bulk create Pins → Auto-publish) reads `feed.xml` once a day and creates a Pin for every new item.
So "publishing" = render the image, add the pin to `data/pins.json` with status `published`, rebuild the feed, commit and push to `main`.

## Daily job (Sun–Fri, 08:00 Israel)
1. `git pull`. Read `data/pins.json` — never repeat a title, topic angle or recipe already there.
2. Pick 2 new pins. Rotation over the week (80% value / 20% direct marketing):
   quick easy recipes · Shabbat cakes · high-protein meals · snack ideas · Kalila-character humor · app feature demo · persistence / food-management tips.
   Roughly 1 of every 5 pins is direct marketing (app demo + CTA). Check what categories ran recently and balance.
3. Light keyword research: one WebSearch for what Hebrew/Israeli audiences search (e.g. "מתכון קל ומהיר", "עוגה לשבת פרווה", "ארוחת ערב עשירה בחלבון"). Use natural Hebrew search phrases in title + description.
4. Write `pins/src/<id>.html` (next 3-digit id) using `assets/style.css` classes and the existing pins as models. Then `python3 tools/render.py <id> <id>` (needs `pip install playwright --break-system-packages && python3 -m playwright install chromium` if missing).
5. Visual QA: Read the PNG. Check: 1000×1500, Hebrew RTL correct, nothing overlapping or cut off, text readable on a phone, brand colors, footer "קלילה" + myklila.com. Fix and re-render until clean.
6. Append to `data/pins.json`: id, date, category, title (≤100 chars), description (≤500 chars, natural, ends with a soft call to action), keywords, link = `https://myklila.com/?utm_source=pinterest&utm_medium=organic&utm_campaign=pins&utm_content=<id>`, status `published`.
7. `python3 tools/build_feed.py` (also writes go/<id>.html redirect pages — Pinterest requires feed links on the claimed domain 3205001-arch.github.io; they forward to the UTM link), commit ("pins <id>, <id>"), `git -c push.negotiate=true push`.
8. If the Google Sheets connector is available, append both rows to the sheet "KLILA Pinterest Manager - מאגר פינים" (id 1qRHd1VPMFvrnn6NA9L2hfiQQPUzlo8lGpW8rQGM0QdM). If not, skip silently.

## Brand rules (must follow)
- Colors: green #64866c, cream background #fcfaf5, Kalila pink #e17872 (light #fbe4e0), dark text #2d2620. Font Rubik (in assets/fonts).
- Kalila character images: `assets/klila/*.png` (ok-wink, walk-happy, walk-side, walk-back). Use only these originals; never draw/redraw her. She always wears her מטפחת (never a hijab-style covering). Character may be mirrored (scaleX(-1)).
- Audience: Israeli, Hebrew, especially Haredi women. Modest, clean, warm, humorous. No photos of women/people. No non-kosher food, no mixing meat & dairy in one dish.
- Vertical 1000×1500, clean professional look, not generic AI look (no emoji clutter, no stock gradients).
- NEVER invent nutrition values, calorie/protein numbers, user testimonials, or weight-loss promises. Recipes: describe ingredients and steps qualitatively.
- App motto: "נהנים. רושמים. ממשיכים." App features: tracking calories & protein by photo, voice or typing; personal guidance with humor; meal ideas; progress tracking.

## Weekly report (Sunday)
Read Pinterest Analytics (last 7 days) in the owner's Chrome: impressions, saves, outbound clicks, top pins. Signups are not directly measurable unless the app reports utm_source=pinterest. Send her a short Hebrew report + 2–3 recommendations, and adjust the category mix in this file's rotation if data clearly shows a winner.
