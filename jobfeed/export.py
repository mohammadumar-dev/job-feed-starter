"""Write the cleaned fresher feed to public/feed.json (static fallback for hosts without the API).

Run: python -m jobfeed.export
"""
import json
from pathlib import Path

from jobfeed.feed import load, search

OUT = Path(__file__).resolve().parent.parent / "public" / "feed.json"

if __name__ == "__main__":
    feed = search(load())
    OUT.write_text(json.dumps(feed, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Wrote {len(feed)} jobs to {OUT}")
