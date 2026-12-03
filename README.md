# Kernels

Bite-sized ideas from books and research. Swipe through short reads, stash the ideas that stick, keep a daily streak, and write your own.

It is a single static web page: `index.html` plus `reads.json`. No build step, no server.

## Adding new reads

Add an entry to the `reads` array in `reads.json`. New reads show under **New this week** on the home screen for 7 days after their `added` date.

```json
{
  "id": "2026-12-09-negotiation",
  "topic": "Communication",
  "title": "Negotiate without fighting",
  "author": "Roger Fisher and William Ury",
  "added": "2026-12-09",
  "ideas": [
    {
      "id": "2026-12-09-negotiation-1",
      "title": "Separate the people from the problem",
      "body": "Two to four sentences, in your own words.",
      "key": "an exact phrase from the body to highlight",
      "source": "Getting to Yes, Roger Fisher and William Ury"
    }
  ]
}
```

- `topic` must be one of: Productivity, Mindset, Thinking, Communication, Health, Money, Creativity, Leadership, Relationships, Habits.
- Every `id` must be unique. Use `<date>-<slug>` for reads and `<read id>-<n>` for ideas.
- `key` is optional and must match words in `body` exactly.

## Your data

Stashes, streaks, likes and your own ideas are saved in your browser (localStorage). They stay on that device and are never sent anywhere.

## Running locally

Open `index.html` through a local web server so `reads.json` can load, for example:

```
python -m http.server 8000
```

then visit http://localhost:8000.
