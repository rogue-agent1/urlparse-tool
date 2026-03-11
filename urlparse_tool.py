#!/usr/bin/env python3
"""urlparse_tool - Parse and manipulate URLs. Zero deps."""
import sys, json
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def parse_url(url):
    p = urlparse(url)
    params = parse_qs(p.query)
    info = {"scheme": p.scheme, "host": p.hostname or "", "port": p.port, "path": p.path, "query": dict(params), "fragment": p.fragment, "username": p.username, "password": p.password}
    return info

def main():
    if len(sys.argv) < 2:
        print("Usage: urlparse_tool.py <url> [--json] [--field name]"); sys.exit(1)
    url = sys.argv[1]
    info = parse_url(url)
    if "--json" in sys.argv:
        print(json.dumps(info, indent=2, default=str))
    elif "--field" in sys.argv:
        idx = sys.argv.index("--field")
        field = sys.argv[idx + 1]
        val = info.get(field, "")
        print(json.dumps(val) if isinstance(val, dict) else val)
    else:
        for k, v in info.items():
            if v: print(f"{k:10s}: {v}")

if __name__ == "__main__":
    main()
