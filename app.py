"""A tiny web app, used to test LaunchPad's first real builds."""

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.getenv("PORT", "8080"))
VERSION = os.getenv("APP_VERSION", "local")[:7]

PAGE = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width">
  <title>LaunchPad hello</title>
  <style>
    body {{ font-family: system-ui, sans-serif; display: grid; place-items: center;
           min-height: 100vh; margin: 0; background: #f4f7f6; color: #16302b; text-align: center; }}
    code {{ background: #dfe9e6; padding: 2px 8px; border-radius: 6px; }}
  </style>
</head>
<body>
  <main>
    <h1>HELLO MY NAME IS SOUJANY AGNIHOTRI</h1>
    <p>Built from a Dockerfile and running in a container.</p>
    <p>Version <code>{VERSION}</code></p>
  </main>
</body>
</html>""".encode()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.reply(200, "text/plain", b"ok")
        elif self.path == "/":
            self.reply(200, "text/html; charset=utf-8", PAGE)
        else:
            self.reply(404, "text/plain", b"Not found")

    def reply(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"Listening on port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
