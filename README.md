# shambhavaa.com: source

This branch (`source`) holds the generator for shambhavaa.com. The `main` branch holds only the built site, which GitHub Pages serves.

## Build and check
    pip install pyswisseph segno playwright pillow && npm install      # once
    python3 src/reports.py                 # sample report files (only when the sample chart or wording changes)
    python3 src/build.py                   # writes out/  (the real site)
    python3 check2.py                      # links, every page at two widths, fees, forms, tools

## Put it live
Copy everything in `out/` over the `main` branch (keep `CNAME` and `worklanceo/`), commit and push. Pages publishes `main` in a minute or two.

## Where things are
- `src/core.py`: layout, header, footer, fees by country (`FEES`), UPI settings.
- `src/build.py`: every reading, question and policy page; booking page; old addresses that redirect (`MOVED`).
- `src/legacy.py` + `legacy/`: the articles and guides. To add an article, add its HTML to `legacy/posts/` in the same shape and list it in `GROUPS`.
- `src/toolpages.py` + `legacy/tools/`: the free tools. Their logic is untouched; colours and layout are rebuilt at build time. `src/vastu-tool.js` is the astro-vastu tool.
- `src/reports.py`, `src/chart.py`, `src/sample-*.html`: the sample files. KP rules follow kundli.py (KP ayanamsa, Placidus, node rules).
- `src/site.css`, `src/site.js`: one stylesheet and one script for the whole site.
- `src/reviews.json`: reviews. Add an entry only for a real client who agreed.

## Switches
- UPI step on the booking page: `UPI_ID` in `src/core.py`. Build with `UPI_ID='' python3 src/build.py` to leave it off (the live site was built this way on 22 Dec 2026, until the UPI ID is confirmed).
- Fees: `FEES` in `src/core.py`. Prices change only on Arihant's word.

## Rules the copy follows
First person ("I"), never "Arihant will…". No invented reviews, counts, urgency or guarantees. No refund promise. Payment by UPI, Wise or Remitly only. Adults only.
