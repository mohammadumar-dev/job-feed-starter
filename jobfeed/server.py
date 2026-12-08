"""Local dev server (stdlib only): GET /jobs -> JSON, everything else -> files in public/.

Run: python -m jobfeed.server [--port 8000]
"""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from jobfeed.api import jobs_response

PUBLIC_DIR = Path(__file__).resolve().parent.parent / "public"

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path.rstrip("/") in ("/jobs", "/api/jobs"):
            status, headers, body = jobs_response(url.query)
            self.send_response(status)
            for k, v in headers.items():
                self.send_header(k, v)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()   # static files from public/ (404 if missing)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), partial(Handler, directory=str(PUBLIC_DIR)))
    print(f"Serving on http://127.0.0.1:{args.port}  (API: /jobs?city=Pune&q=analyst)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()
