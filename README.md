# urlparse_tool

Parse, build, and manipulate URLs. Extract components, encode/decode, join paths.

## Usage

```bash
python3 urlparse_tool.py parse "https://user:pass@example.com:8080/path?q=hello#top"
python3 urlparse_tool.py encode "hello world/foo"
python3 urlparse_tool.py decode "hello%20world"
python3 urlparse_tool.py build --host example.com --path /api --query "key=val"
python3 urlparse_tool.py query "https://example.com?a=1&b=2"
python3 urlparse_tool.py join "https://example.com/base/" "../other"
python3 urlparse_tool.py compare "https://example.com" "http://example.com"
```

## Zero dependencies. Single file. Python 3.8+.
