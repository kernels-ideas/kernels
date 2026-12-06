# Floorwise

Retail know-how in bite-sized cards: store operations, inventory control, visual merchandising, buying, retail math, customer experience, selling, consumer psychology, loss prevention, supply chain, retail strategy, founder stories, leadership and coaching. Swipe through short reads, stash the ideas that stick, keep a daily streak, and write your own.

It is a single static web page: `index.html` plus `reads.json`. No build step is needed to serve it.

## Adding new reads

All content lives in `tools/content*.py`: `content.py` and `content2.py` hold dated reads, and `content3.py` to `content5.py` hold one read per book, dated automatically. Add a read to `WEEKLY`, then run:

```
python3 tools/build.py
```

The script checks every read and writes `reads.json`. Built-in reads (`BUILTIN`) are written into `index.html` so the app still works if `reads.json` can't load. New reads show under **New this week** for 7 days after their `added` date.

Rules the build enforces:
- `topic` must be one of: Store Ops, Inventory, Visual Merch, Buying, Retail Math, Customer, Selling, Psychology, Loss Prevention, Supply Chain, Strategy, Stories, Management, Leadership, Coaching.
- Every id is unique. Read ids are `<added>-<slug>`; idea ids are `<read id>-<n>`.
- `key` (the highlighted phrase) must match words in the body exactly.
- Bodies are 1 to 4 sentences, at most 400 characters.

Sources that are methods rather than books (ending in "practice", "principle", "basics", "planning", "adage" or "theory") get no Goodreads or Wikipedia links.

## Your data

There are no accounts. Stashes, streaks, likes and your own ideas are saved in your browser (localStorage) and never sent anywhere. To add sign-in and sync later, create a Firebase project and paste its web config into `FB_CONFIG` in `index.html`.

## Running locally

```
python3 -m http.server 8000
```

then visit http://localhost:8000.
