#!/usr/bin/env python3
"""urlparse_tool — Parse, build, and manipulate URLs.

Usage:
    urlparse_tool.py parse "https://example.com:8080/path?q=hello&lang=en#section"
    urlparse_tool.py encode "hello world/foo"
    urlparse_tool.py decode "hello%20world%2Ffoo"
    urlparse_tool.py build --scheme https --host example.com --path /api --query "key=val"
    urlparse_tool.py query "https://example.com?a=1&b=2&a=3"
    urlparse_tool.py join "https://example.com/base/" "../other/page"
"""

import sys
import json
import argparse
from urllib.parse import (
    urlparse, urlunparse, urlencode, parse_qs, parse_qsl,
    quote, unquote, urljoin, urlsplit
)


def cmd_parse(args):
    u = urlparse(args.url)
    info = {
        'scheme': u.scheme,
        'host': u.hostname or '',
        'port': u.port,
        'username': u.username,
        'password': u.password,
        'path': u.path,
        'query': u.query,
        'fragment': u.fragment,
        'params': dict(parse_qsl(u.query)),
        'netloc': u.netloc,
    }
    if args.json:
        print(json.dumps(info, indent=2))
    else:
        for k, v in info.items():
            if v or k in ('scheme', 'host', 'path'):
                if isinstance(v, dict):
                    print(f'{k}:')
                    for pk, pv in v.items():
                        print(f'  {pk} = {pv}')
                else:
                    print(f'{k}: {v}')


def cmd_encode(args):
    print(quote(args.text, safe=args.safe))


def cmd_decode(args):
    print(unquote(args.text))


def cmd_build(args):
    query = ''
    if args.query:
        # Accept "key=val&key2=val2" or multiple --query flags
        parts = []
        for q in args.query:
            parts.extend(q.split('&'))
        pairs = [p.split('=', 1) for p in parts if '=' in p]
        query = urlencode(pairs)
    
    netloc = args.host or ''
    if args.port:
        netloc += f':{args.port}'
    if args.user:
        prefix = args.user
        if args.password:
            prefix += f':{args.password}'
        netloc = f'{prefix}@{netloc}'
    
    url = urlunparse((
        args.scheme or 'https',
        netloc,
        args.path or '/',
        '',
        query,
        args.fragment or '',
    ))
    print(url)


def cmd_query(args):
    u = urlparse(args.url)
    params = parse_qs(u.query, keep_blank_values=True)
    if args.json:
        print(json.dumps(params, indent=2))
    else:
        for k, values in params.items():
            for v in values:
                print(f'{k} = {v}')


def cmd_join(args):
    result = urljoin(args.base, args.path)
    print(result)


def cmd_compare(args):
    a = urlparse(args.url_a)
    b = urlparse(args.url_b)
    
    fields = ['scheme', 'netloc', 'path', 'params', 'query', 'fragment']
    same = True
    for f in fields:
        va, vb = getattr(a, f), getattr(b, f)
        if va != vb:
            print(f'  {f}: {va!r} ≠ {vb!r}')
            same = False
    
    if same:
        print('URLs are equivalent')
    else:
        print(f'\nEffectively {"same" if a.geturl() == b.geturl() else "different"}')


def main():
    p = argparse.ArgumentParser(description='URL parser and builder')
    p.add_argument('--json', action='store_true')
    sub = p.add_subparsers(dest='cmd', required=True)

    s = sub.add_parser('parse', help='Parse URL into components')
    s.add_argument('url')
    s.set_defaults(func=cmd_parse)

    s = sub.add_parser('encode', help='URL-encode a string')
    s.add_argument('text')
    s.add_argument('--safe', default='', help='Characters to not encode')
    s.set_defaults(func=cmd_encode)

    s = sub.add_parser('decode', help='URL-decode a string')
    s.add_argument('text')
    s.set_defaults(func=cmd_decode)

    s = sub.add_parser('build', help='Build URL from components')
    s.add_argument('--scheme', default='https')
    s.add_argument('--host', required=True)
    s.add_argument('--port', type=int)
    s.add_argument('--path', default='/')
    s.add_argument('--query', nargs='+')
    s.add_argument('--fragment')
    s.add_argument('--user')
    s.add_argument('--password')
    s.set_defaults(func=cmd_build)

    s = sub.add_parser('query', help='Extract query parameters')
    s.add_argument('url')
    s.set_defaults(func=cmd_query)

    s = sub.add_parser('join', help='Join base URL with relative path')
    s.add_argument('base')
    s.add_argument('path')
    s.set_defaults(func=cmd_join)

    s = sub.add_parser('compare', help='Compare two URLs')
    s.add_argument('url_a')
    s.add_argument('url_b')
    s.set_defaults(func=cmd_compare)

    args = p.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
