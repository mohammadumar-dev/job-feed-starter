# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
See `ISSUE.md` for the task and `NOTES.md` for what changed.

**Live:** https://job-feed-starter-rho.vercel.app · API: https://job-feed-starter-rho.vercel.app/jobs?city=Pune&q=analyst

## Run
```bash
pip install -r requirements-dev.txt   # just pytest; the app itself has no dependencies
pytest -q                             # 10 tests (3 original + 7 for search/API)
python -m jobfeed.server              # http://127.0.0.1:8000  (page) and /jobs (API)
```

## API
`GET /jobs?city=Pune&q=analyst` returns a JSON array of fresher posts, newest first.
- `city`: optional, case-insensitive, understands aliases (`bangalore` → Bengaluru)
- `q`: optional, case-insensitive substring of the job title
- `fresher_only`: default `true`; pass `false` to include all experience levels

Python: `from jobfeed.feed import load, search; search(load(), city="Pune", role_contains="analyst")`

## Frontend
`public/index.html`: one mobile-first page with a city filter and search. It uses `/jobs` when the API is available,
otherwise `public/feed.json` (regenerate with `python -m jobfeed.export`).

## Deploy
Deployed on Vercel. `vercel.json` serves `public/` and rewrites `/jobs` to the Python function in `api/jobs.py`: `vercel deploy --prod`.
On static hosts (GitHub Pages or Netlify), publish `public/` and the page uses `feed.json`.
