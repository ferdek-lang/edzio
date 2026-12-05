"""Serwer do testów Edzia: odpowiada JSON-em z tym, co dostał (metoda, ścieżka, nagłówki, treść).
/status/<n> - taki status, /przekieruj - 302 na /cel, /wolno - śpi 5 s. Port w pliku podanym jako argument."""
import json
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer


class Echo(BaseHTTPRequestHandler):
    def obsluz(self):
        if self.path == "/przekieruj":
            self.send_response(302)
            self.send_header("Location", "/cel")
            self.end_headers()
            return
        if self.path == "/wolno":
            time.sleep(5)
        dl = int(self.headers.get("Content-Length") or 0)
        tresc = self.rfile.read(dl).decode("utf-8") if dl else ""
        status = int(self.path.split("/")[2]) if self.path.startswith("/status/") else 200
        cialo = json.dumps({"metoda": self.command, "sciezka": self.path, "tresc": tresc,
                            "typ": self.headers.get("Content-Type"), "piwo": self.headers.get("X-Piwo")},
                           ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("X-Serwer", "Kiepscy")
        self.send_header("Content-Length", str(len(cialo)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(cialo)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = do_HEAD = obsluz

    def log_message(self, *a):
        pass


serwer = HTTPServer(("127.0.0.1", 0), Echo)
with open(sys.argv[1], "w") as f:
    f.write(str(serwer.server_address[1]))
serwer.serve_forever()
