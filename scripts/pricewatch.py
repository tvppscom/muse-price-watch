#!/usr/bin/env python3
"""price-watch: watch prices on web pages and report changes.
By tvppscom - free online toolbox: www.tvpps.com
Standard library only, read-only. State is explicit JSON, saved atomically.
Prices keep currency and billing period when the page states them.
Usage:
  pricewatch.py [--state PATH] add <name> <url> [regex]
  pricewatch.py [--state PATH] check|list
  pricewatch.py [--state PATH] remove <name>
"""
import argparse, gzip, html, json, os, re, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = "Mozilla/5.0 (compatible; price-watch/1.1; personal read-only tool)"
PRICE_RE = re.compile(r"(?P<cur>[$¥￥€£]|USD|CNY|RMB|EUR|GBP)?\s*(?P<num>\d{1,6}(?:,\d{3})*(?:\.\d{1,2})?)\s*(?P<unit>美元|元|/yr|/year|/mo|/month|元/年|元/月|/年|/月|per year|per month)?", re.I)
CURRENCY = {"$": "USD", "USD": "USD", "美元": "USD", "¥": "CNY", "￥": "CNY", "CNY": "CNY", "RMB": "CNY", "元": "CNY", "€": "EUR", "EUR": "EUR", "£": "GBP", "GBP": "GBP"}

def default_state():
    return Path.home()/".local/state/price-watch/state.json"

def load(path):
    if not path.exists(): return {}
    return json.loads(path.read_text(encoding="utf-8"))

def save(path, state):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    os.replace(tmp, path)

def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read(2000000)
        if r.headers.get("Content-Encoding") == "gzip": raw = gzip.decompress(raw)
        charset = r.headers.get_content_charset()
    if not charset:
        m = re.search(rb'charset\s*=\s*["\']?([a-zA-Z0-9._-]+)', raw[:4096], re.I)
        charset = m.group(1).decode("ascii", "ignore") if m else "utf-8"
    try: page = raw.decode(charset)
    except Exception: page = raw.decode("utf-8", "replace")
    page = re.sub(r"(?is)<(script|style).*?</\1>", " ", page)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))

def period_of(unit, context=""):
    unit = (unit or "").lower()
    if unit in ("/yr", "/year", "元/年", "/年", "per year"): return "year"
    if unit in ("/mo", "/month", "元/月", "/月", "per month"): return "month"
    s = context.lower()
    if any(x in s for x in ("annually", "年付")): return "year"
    if any(x in s for x in ("monthly", "月付")): return "month"
    return None

def parse_prices(text):
    found = []
    for m in PRICE_RE.finditer(text):
        cur_raw, unit = m.group("cur"), m.group("unit")
        # Avoid treating every bare number as a price.
        if not cur_raw and not unit: continue
        amount = float(m.group("num").replace(",", ""))
        if not (0.5 <= amount <= 100000): continue
        currency = CURRENCY.get((cur_raw or unit or "").upper(), CURRENCY.get(cur_raw or unit))
        context = text[max(0, m.start()-30):m.end()+30]
        item = {"amount": amount, "currency": currency, "period": period_of(unit, context)}
        if item not in found: found.append(item)
    return sorted(found, key=lambda x: (x["currency"] or "", x["period"] or "", x["amount"]))[:20]

def extract(url, pattern=None):
    text = fetch_text(url)
    if pattern:
        m = re.search(pattern, text)
        if not m: return None
        value = m.group(1) if m.groups() else m.group(0)
        prices = parse_prices(value)
        return prices[0] if prices else {"raw": value}
    return parse_prices(text)

def now(): return datetime.now(timezone.utc).isoformat()

def main(argv=None):
    p = argparse.ArgumentParser(description="Watch page prices with currency/period and atomic state.")
    p.add_argument("--state", help="state JSON path")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("name"); a.add_argument("url"); a.add_argument("regex", nargs="?")
    sub.add_parser("check"); sub.add_parser("list")
    r = sub.add_parser("remove"); r.add_argument("name")
    args = p.parse_args(argv)
    path = Path(args.state).expanduser() if args.state else default_state()
    state = load(path)
    if args.cmd == "add":
        value = extract(args.url, args.regex)
        state[args.name] = {"url": args.url, "pattern": args.regex, "value": value,
                            "since": now(), "history": [{"time": now(), "value": value}]}
        save(path, state); print(json.dumps({"watching": args.name, "value": value, "state": str(path)}, ensure_ascii=False))
    elif args.cmd == "check":
        changed = 0
        for name, w in state.items():
            try: value = extract(w["url"], w.get("pattern"))
            except Exception as e: print(f"{name}: error {e}"); continue
            if value != w.get("value"):
                print(f"CHANGED {name}: {w.get('value')} -> {value}  {w['url']}")
                w["value"] = value; w.setdefault("history", []).append({"time": now(), "value": value}); changed += 1
            else:
                print(f"same {name}: {value}")
        save(path, state); print(f"{changed} changed")
    elif args.cmd == "list":
        for name, w in state.items():
            print(f"{name}: {w.get('value')}  {w['url']}  since {w.get('since')}")
    elif args.cmd == "remove":
        existed = state.pop(args.name, None) is not None
        save(path, state); print("removed" if existed else "not found")
        return 0 if existed else 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
