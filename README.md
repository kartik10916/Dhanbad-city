# Dhanbad — Coal History & Newer Sights

A small Flask website that tells two intertwined stories about Dhanbad,
Jharkhand: its century-long identity as India's coal capital, and the dams,
lakes, falls and campuses that make up its life above ground today.

## Pages

- **Home** (`/`) — hero + short previews of both stories
- **Coal History** (`/history`) — a ten-point timeline from 1880 to today
- **Newer Sights** (`/sights`) — cards for Maithon Dam, Panchet Dam,
  Topchanchi Lake & Sanctuary, Bhatinda Falls, Birsa Munda Park, Shakti
  Mandir, and the IIT (ISM) campus

## Running it locally

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## Project structure

```
app.py                  Flask app + all page content (edit here to change text)
templates/
  base.html              Shared layout: nav, icon sprite, footer
  index.html             Home page
  history.html           Coal history timeline
  sights.html             Newer sights grid
static/
  css/style.css           Design system (colors, type, layout)
  js/main.js              Scroll-reveal animation
```

## Notes

- All imagery is hand-drawn inline SVG (no external photos), so the site
  has no broken-image or licensing risk.
- Content is paraphrased from public sources (Wikipedia, Britannica,
  district tourism pages, IIT (ISM) Dhanbad's own history page) — dates
  and figures worth double-checking before any official/public use are
  the fire-fuel tonnage estimate and the coking-coal reserve figure, both
  of which vary slightly across sources.
