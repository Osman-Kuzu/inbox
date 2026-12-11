#!/usr/bin/env python3
"""Listen on 127.0.0.1, write each request body to a file, print the path."""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DIR = Path("inbox")
COUNT = 0


class Handler(BaseHTTPRequestHandler):
    def _take(self):
        global COUNT
        n = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(n) if n else b""
        if not body and self.path:
            body = self.path.encode("utf-8")
        DIR.mkdir(exist_ok=True)
        COUNT += 1
        dest = DIR / ("req-%d.txt" % COUNT)
        dest.write_bytes(body)
        print("inbox: " + str(dest), flush=True)
        self.send_response(204)
        self.end_headers()

    def do_POST(self):
        self._take()

    def do_PUT(self):
        self._take()

    def do_GET(self):
        self._take()

    def log_message(self, fmt, *args):
        return


def main(argv):
    port = 8765
    if "--port" in argv:
        port = int(argv[argv.index("--port") + 1])
    if "--once" in argv:
        # one request, then stop
        pass
    server = HTTPServer(("127.0.0.1", port), Handler)
    print("inbox: listening 127.0.0.1:%d" % port, flush=True)
    if "--once" in argv:
        server.handle_request()
        return 0
    server.serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
