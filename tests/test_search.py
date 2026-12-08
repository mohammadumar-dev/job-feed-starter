"""Extra tests for search() and the /jobs handler. The original tests/test_feed.py is unchanged."""
import json

from jobfeed.feed import load, search, fresher_feed, clean_url, is_fresher
from jobfeed.api import jobs_response

JOBS = [
    {"id": "1", "company": "Acme", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"id": "2", "company": "Acme", "title": "Data Analyst Intern", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-20", "url": "https://x/2?utm_source=feed"},
    {"id": "3", "company": "Kite", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-25", "url": "https://x/3"},
    {"id": "4", "company": "Kite", "title": "Designer", "city": "bangalore", "experience": "Internship", "posted_on": "2026-11-10", "url": "https://x/4"},
]

def test_search_city_and_role_newest_first():
    out = search(JOBS, city="pune", role_contains="ANALYST")
    assert [j["id"] for j in out] == ["2", "1"]          # fresher only, newest first
    assert all(j["city"] == "Pune" for j in out)

def test_search_fresher_only_false_includes_seniors():
    assert [j["id"] for j in search(JOBS, city="Pune", role_contains="analyst", fresher_only=False)] == ["3", "2", "1"]

def test_search_city_alias_and_no_filters():
    assert [j["id"] for j in search(JOBS, city="Bengaluru")] == ["4"]
    assert [j["id"] for j in search(JOBS)] == ["2", "4", "1"]
    assert search(JOBS, city="Atlantis") == []

def test_search_does_not_mutate_input_and_strips_tracking():
    before = json.dumps(JOBS)
    out = search(JOBS, role_contains="intern")
    assert out[0]["url"] == "https://x/2" and json.dumps(JOBS) == before

def test_clean_url_keeps_other_params():
    assert clean_url("https://x/1?utm_source=a&id=7&UTM_medium=b") == "https://x/1?id=7"

def test_fresher_feed_has_no_seniors_or_duplicates():
    feed = fresher_feed(load())
    assert feed and all(is_fresher(j) for j in feed)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"].lower()) for j in feed]
    assert len(keys) == len(set(keys))

def test_jobs_endpoint_json():
    status, headers, body = jobs_response("city=Pune&q=analyst")
    data = json.loads(body)
    assert status == 200 and headers["Content-Type"].startswith("application/json")
    assert data == search(load(), city="Pune", role_contains="analyst")
    assert len(json.loads(jobs_response("fresher_only=false")[2])) > len(json.loads(jobs_response("")[2]))
