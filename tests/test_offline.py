#!/usr/bin/env python3
"""Offline self-check: no network, no account, no paid service."""
import importlib.util, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name, rel):
    spec=importlib.util.spec_from_file_location(name, ROOT/rel)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
def skill_text(): return (ROOT/"SKILL.md").read_text(encoding="utf-8")
def check_frontmatter():
    text=skill_text(); assert text.startswith("---\n"), "missing frontmatter"
    assert f"name: {ROOT.name}" in text.split("---",2)[1], "name mismatch"
    assert "description:" in text.split("---",2)[1], "missing description"

import tempfile
def main():
    check_frontmatter(); m=load("pricewatch","scripts/pricewatch.py")
    prices=m.parse_prices("Plan $12.50/mo or ¥299/年, setup 100")
    assert {"amount":12.5,"currency":"USD","period":"month"} in prices
    assert {"amount":299.0,"currency":"CNY","period":"year"} in prices
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/"state.json"; m.save(p,{"x":{"value":prices}}); assert m.load(p)["x"]["value"]==prices
    print("price-watch offline ok")
if __name__=="__main__": main()
