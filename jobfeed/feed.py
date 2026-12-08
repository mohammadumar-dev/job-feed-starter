"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path=DATA_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())                      # trim + collapse inner spaces
    return CITY_ALIASES.get(c.lower(), c.title())   # alias lookup is case-insensitive

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None   # "0-2 yrs" -> 0, not 2

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _dedupe_key(job):
    return (job["company"].strip().lower(), job["title"].strip().lower(), normalize_city(job["city"]).lower())

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city), ignoring case and city aliases."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(job):
    return dict(job, city=normalize_city(job["city"]))

def fresher_feed(jobs):
    # Filter first, then dedupe: otherwise a senior post can shadow a fresher post with the same key.
    return [_clean(j) for j in dedupe([j for j in jobs if is_fresher(j)])]
