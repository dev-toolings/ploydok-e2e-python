"""Read-only example product catalogue for the Ploydok lab. All prices are simulated."""

import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

FINISHES = [
    {"id": "sky", "name": "Bleu ciel", "hex": "#bfd4e4"},
    {"id": "silver", "name": "Argent", "hex": "#dedfe1"},
    {"id": "sand", "name": "Lumière stellaire", "hex": "#e9dac7"},
    {"id": "midnight", "name": "Minuit", "hex": "#444c5b"},
]
MEMORY = [
    {"gb": 16, "extra": 0},
    {"gb": 24, "extra": 23000},
    {"gb": 32, "extra": 46000},
]
DISKS = [
    {"gb": 256, "extra": 0},
    {"gb": 512, "extra": 23000},
    {"gb": 1024, "extra": 46000},
]

MODELS = [
    {
        "id": code,
        "name": "MacBook Air",
        "chip": "M4",
        "inch": inch,
        "base": price,
        "weight": weight,
        "finishes": FINISHES,
        "memory": MEMORY,
        "storage": DISKS,
    }
    for code, inch, price, weight in (
        ("air-13", 13, 119900, "1,24 kg"),
        ("air-15", 15, 149900, "1,51 kg"),
    )
]
CATALOG = {"currency": "EUR", "simulated": True, "models": MODELS}


def lookup(url: str) -> tuple[HTTPStatus, dict]:
    route = urlsplit(url).path
    if route in ("/", "/v1/catalog"):
        return HTTPStatus.OK, CATALOG
    if route == "/health":
        return HTTPStatus.OK, {"ok": True, "service": "catalog-python"}
    for model in MODELS:
        if route == f"/v1/models/{model['id']}":
            return HTTPStatus.OK, model
    return HTTPStatus.NOT_FOUND, {"error": "not_found"}


class CatalogHandler(BaseHTTPRequestHandler):
    server_version = "Catalog"
    sys_version = ""

    def do_GET(self):
        status, data = lookup(self.path)
        body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Demo-Revision", "catalog-20261228-a2")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command == "GET":
            self.wfile.write(body)

    do_HEAD = do_GET

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    with ThreadingHTTPServer(
        ("0.0.0.0", int(os.getenv("PORT", "8080"))), CatalogHandler
    ) as server:
        server.serve_forever()
