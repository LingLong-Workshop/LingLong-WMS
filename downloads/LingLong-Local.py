"""Optional loopback launcher for browsers with limited local file access."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser
from threading import Timer

page = Path(__file__).with_name("LingLong-WMS-V0.9.8.5.html").read_bytes()
address = ("127.0.0.1", 18982)
host = "%s:%d" % address
url = "http://" + host + "/"

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != host or self.path != "/":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(page)

if __name__ == "__main__":
    with ThreadingHTTPServer(address, App) as server:
        print(url, "   Ctrl+C 停止服务 / Stop", flush=True)
        Timer(0.4, webbrowser.open, args=(url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
