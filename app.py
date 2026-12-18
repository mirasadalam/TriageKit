from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from model import Router, load

name, method, port = "TriageKit", "NAIVE BAYES", 8041
intro = "Enter a support ticket to see which team should receive it."
action, example = "Route ticket", "My login code expired"
router = Router(load("train.csv"))


def predict(query):
    return [router.route(query)]



def render(query):
    cards = "".join(f"<article><b>{escape(title)}</b><p>{escape(detail)}</p></article>"
                    for title, detail in predict(query)) if query else ""
    return f"""<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1"><title>{name}</title>
<style>
body{{background:#f4f6f2;color:#142e2a;font:17px/1.55 system-ui;margin:9vh auto;padding:0 5%;max-width:780px}}
small,b{{color:#006756}}small{{letter-spacing:2px;font-weight:bold}}
h1{{font-size:clamp(44px,8vw,76px);letter-spacing:-.06em;margin:12px 0 0}}
form{{display:flex;gap:8px;flex-wrap:wrap;margin:32px 0}}
input,button,article{{font:inherit;padding:16px;border-radius:12px;border:1px solid #cedbd5}}
input{{flex:1;min-width:0}}button{{background:#095e50;color:white;cursor:pointer}}
article{{background:white;margin:12px 0;padding:24px;overflow-wrap:anywhere}}p{{margin:8px 0}}
</style><main><small>LOCAL DEMO / {method}</small><h1>{name}</h1>
<p>{intro}</p><form><input aria-label="Query" name=q required maxlength=500 value="{escape(query)}">
<button>{action} &rarr;</button></form>{cards}<p>Sample data · For demonstration only</p></main></html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlsplit(self.path).query).get("q", [example])[0][:500]
        page = render(query).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)


if __name__ == "__main__":
    print(f"Open http://127.0.0.1:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
