"""Framework-free handler for GET /jobs, shared by the local server and the Vercel function."""
import json
from functools import lru_cache
from urllib.parse import parse_qs

from jobfeed.feed import load, search

FALSE_VALUES = {"0", "false", "no", "off"}

@lru_cache(maxsize=1)
def _jobs():
    return tuple(load())   # read data/jobs.json once per process

def jobs_response(query_string=""):
    """Return (status, headers, body_bytes) for GET /jobs?city=Pune&q=analyst[&fresher_only=false]."""
    params = parse_qs(query_string or "")
    get = lambda k: (params.get(k) or [""])[0].strip()
    fresher_only = get("fresher_only").lower() not in FALSE_VALUES
    results = search(list(_jobs()), city=get("city") or None, role_contains=get("q") or None, fresher_only=fresher_only)
    headers = {
        "Content-Type": "application/json; charset=utf-8",
        "Access-Control-Allow-Origin": "*",
        "Cache-Control": "public, max-age=60",
    }
    return 200, headers, json.dumps(results, ensure_ascii=False).encode("utf-8")
