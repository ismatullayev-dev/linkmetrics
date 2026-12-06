import re
from urllib.parse import urlsplit

def validate_url(url):
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password or any(c.isspace() or ord(c)<32 for c in url):
        raise ValueError("Enter a valid HTTP(S) URL")
    return url

def validate_alias(alias):
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,32}", alias) or alias in {"docs","redoc","openapi.json","links"}:
        raise ValueError("Invalid or reserved alias")
    return alias
