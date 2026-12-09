#!/usr/bin/env python3
"""Small form service for the WIPP website. No extra packages: Python 3 + the AWS CLI.

Listens on 127.0.0.1:3001. Nginx sends POST /api/form here.
It checks the message, emails it to the office through Amazon SES, and keeps a copy in a log file.

Settings come from environment variables (see rispoli-forms.env.example):
  SES_FROM, SES_TO, AWS_REGION, AWS_PROFILE, LOG_FILE
"""
import json, os, re, subprocess, sys, time, html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SES_FROM = os.environ["SES_FROM"]
SES_TO = [a.strip() for a in os.environ["SES_TO"].split(",") if a.strip()]
REGION = os.environ.get("AWS_REGION", "us-east-1")
PROFILE = os.environ.get("AWS_PROFILE", "ses-send")
LOG_FILE = os.environ.get("LOG_FILE", "/var/log/rispoli-forms.jsonl")
MAX_BODY = 20_000
LIMIT, WINDOW = 5, 600  # 5 messages per 10 minutes per visitor
hits: dict[str, list[float]] = {}

FIELDS = [("name", "Name"), ("phone", "Phone"), ("email", "Email"), ("office", "Office"),
          ("interest", "Interested in"), ("time", "Best time to call"), ("message", "Message")]
TITLES = {"appointment": "Appointment request", "contact": "Website message", "home": "Website message (home page)"}


def clean(v, n=2000):
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(v or "")).strip()[:n]


def limited(ip):
    now = time.time()
    h = [t for t in hits.get(ip, []) if now - t < WINDOW]
    if len(h) >= LIMIT:
        hits[ip] = h
        return True
    h.append(now)
    hits[ip] = h
    return False


def send_mail(kind, d):
    subject = f"{TITLES.get(kind, 'Website message')}: {d['name']}"[:200]
    text = "\n".join(f"{label}: {d.get(k) or '-'}" for k, label in FIELDS)
    body = "".join(f"<p><b>{html.escape(label)}:</b> {html.escape(d.get(k) or '-')}</p>" for k, label in FIELDS)
    msg = {
        "Simple": {
            "Subject": {"Data": subject, "Charset": "UTF-8"},
            "Body": {"Text": {"Data": text, "Charset": "UTF-8"}, "Html": {"Data": body, "Charset": "UTF-8"}},
        }
    }
    cmd = ["aws", "sesv2", "send-email", "--region", REGION, "--profile", PROFILE,
           "--from-email-address", SES_FROM,
           "--destination", json.dumps({"ToAddresses": SES_TO}),
           "--content", json.dumps(msg)]
    if d.get("email") and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", d["email"]):
        cmd += ["--reply-to-addresses", d["email"]]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[:500])


class Handler(BaseHTTPRequestHandler):
    server_version = "wipp-forms"

    def reply(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):  # keep the journal quiet; we write our own log
        pass

    def do_POST(self):
        if self.path.split("?")[0] != "/api/form":
            return self.reply(404, {"ok": False})
        ip = (self.headers.get("X-Real-IP") or self.client_address[0])
        try:
            n = int(self.headers.get("Content-Length", "0"))
            if n <= 0 or n > MAX_BODY:
                return self.reply(413, {"ok": False, "error": "too large"})
            raw = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            return self.reply(400, {"ok": False, "error": "bad request"})
        if clean(raw.get("company")):  # spam trap: real people leave it empty
            return self.reply(200, {"ok": True})
        d = {k: clean(raw.get(k), 4000 if k == "message" else 200) for k, _ in FIELDS}
        kind = clean(raw.get("form"), 20)
        if not d["name"] or not d["phone"]:
            return self.reply(422, {"ok": False, "error": "name and phone are required"})
        if limited(ip):
            return self.reply(429, {"ok": False, "error": "too many messages, please call us"})
        record = {"received": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "form": kind, **d}
        try:
            with open(LOG_FILE, "a") as f:
                f.write(json.dumps(record) + "\n")
        except OSError as e:
            print("log error:", e, file=sys.stderr)
        try:
            send_mail(kind, d)
        except Exception as e:
            print("mail error:", e, file=sys.stderr)
            return self.reply(502, {"ok": False, "error": "could not send"})
        self.reply(200, {"ok": True})


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 3001), Handler).serve_forever()
