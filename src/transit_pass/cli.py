"""CLI + local server (127.0.0.1:18420, stdlib only)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, chart_svg, demo_analysis, demo_text
from .web import PAGE

def public(a):
    return {"agent": a["agent"], "summary": a["summary"], "items": a["items"]}

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def send_body(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self.send_body(200, "text/html; charset=utf-8", PAGE)
        elif self.path == "/api/health":
            self.send_body(200, "application/json", '{"ok":true,"agente":"ara1842","porta":18420}')
        elif self.path == "/api/demo":
            self.send_body(200, "application/json", json.dumps(public(demo_analysis())))
        else:
            self.send_body(404, "application/json", '{"error":"not found"}')
    def do_POST(self):
        if self.path != "/api/calculate":
            self.send_body(404, "application/json", '{"error":"not found"}')
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self.send_body(200, "application/json", json.dumps(public(analyze(data))))
        except Exception as e:
            self.send_body(400, "application/json", json.dumps({"error": str(e)}))

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1842 1.0.0"); return 0
    if cmd == "demo":
        sys.stdout.write(demo_text()); return 0
    if cmd == "calculate":
        if len(args) < 2:
            print("usage: ara1842 calculate <file.json>", file=sys.stderr); return 2
        try:
            with open(args[1], encoding="utf-8") as f:
                a = analyze(json.load(f))
        except Exception as e:
            print(f"error: {e}", file=sys.stderr); return 1
        for i in a["items"]:
            print(f"- {i['name']:<22} {i['detail']}")
        print(a["headline"]); return 0
    if cmd == "grafico":
        svg = chart_svg(demo_analysis())
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f:
                f.write(svg)
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        print("ARA 1842 at http://127.0.0.1:18420 (Ctrl+C to stop)")
        HTTPServer(("127.0.0.1", 18420), Handler).serve_forever()
        return 0
    print("usage: ara1842 [demo|calculate <file.json>|grafico [path]|serve|--version]", file=sys.stderr)
    return 2
