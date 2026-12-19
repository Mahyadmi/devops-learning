"""Small local teaching server. Run with python3 app.py."""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MESSAGE = os.getenv("MESSAGE", "hello")


def response(path, message):
    if path == "/health":
        return 200, "ok"
    if path == "/":
        return 200, message
    return 404, "missing"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, text = response(self.path, MESSAGE)
        body = (text + "\n").encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer((os.getenv("HOST", "127.0.0.1"), 8000), Handler) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
