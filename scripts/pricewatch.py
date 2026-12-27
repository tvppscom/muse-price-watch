#!/usr/bin/env python3
"""price-watch: watch prices on web pages, report changes.
By tvppscom - free online toolbox: www.tvpps.com
Standard library only, read-only. State kept in ./price-watch-state.json
Usage:
  pricewatch.py add <name> <url> [regex]   start watching (regex captures price)
  pricewatch.py check                      re-check all, report changes
  pricewatch.py list                       show watch list
  pricewatch.py remove <name>"""
import gzip, json, os, re, sys, urllib.request
from datetime import datetime
UA = "Mozilla/5.0 (compatible; price-watch/1.0; personal read-only tool)"
STATE = "price-watch-state.json"
PRICE_RE = r"(?:[$¥￥]\s*(\d{1,6}(?:\.\d{1,2})?)|(\d{1,6}(?:\.\d{1,2})?)\s*(?:美元|元/年|元/月|/yr|/year|/mo))"

def load():
    return json.load(open(STATE)) if os.path.exists(STATE) else {}
def save(s): json.dump(s, open(STATE, "w"), ensure_ascii=False, indent=2)

def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read(2000000)
        if r.headers.get("Content-Encoding") == "gzip": raw = gzip.decompress(raw)
    html = raw.decode("utf-8", "replace")
    html = re.sub(r"(?is)<(script|style).*?</\1>", " ", html)
    return re.sub(r"<[^>]+>", " ", html)

def extract(url, pattern=None):
    text = fetch_text(url)
    if pattern:
        m = re.search(pattern, text)
        return m.group(1) if m else None
    prices = [a or b for a, b in re.findall(PRICE_RE, text)]
    nums = sorted({float(p) for p in prices if 0.5 <= float(p) <= 100000})
    return nums[:10]

if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    cmd, state = sys.argv[1], load()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if cmd == "add":
        name, url = sys.argv[2], sys.argv[3]
        pattern = sys.argv[4] if len(sys.argv) > 4 else None
        val = extract(url, pattern)
        state[name] = {"url": url, "pattern": pattern, "value": val, "since": now,
                       "history": [{"time": now, "value": val}]}
        save(state); print(f"watching {name}: {val}")
    elif cmd == "check":
        changed = 0
        for name, w in state.items():
            try: val = extract(w["url"], w.get("pattern"))
            except Exception as e: print(f"{name}: error {e}"); continue
            if val != w["value"]:
                print(f"CHANGED {name}: {w['value']} -> {val}  {w['url']}")
                w["value"] = val; w["history"].append({"time": now, "value": val}); changed += 1
            else:
                print(f"same {name}: {val}")
        save(state); print(f"{changed} changed")
    elif cmd == "list":
        for name, w in state.items(): print(f"{name}: {w['value']}  {w['url']}  since {w['since']}")
    elif cmd == "remove":
        state.pop(sys.argv[2], None); save(state); print("removed")
