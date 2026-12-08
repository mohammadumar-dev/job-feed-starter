"""Vercel Python function for GET /jobs (vercel.json rewrites /jobs -> /api/jobs). Not deployed yet."""
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from jobfeed.api import jobs_response  # noqa: E402

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, headers, body = jobs_response(urlsplit(self.path).query)
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)
