"""Daily reads, added by the scheduled Floorwise routine (two a day, like Kernels).
Format matches WEEKLY in content.py:
  ("YYYY-MM-DD", "slug", "Topic", "Read title", "Author", [
      ("Idea title", "Body, 1-4 sentences, max 400 chars.", "exact phrase from body", "Source"),
      ...3 ideas...
  ]),
Append new entries at the end. Run python3 tools/build.py afterwards."""
DAILY = [
]
