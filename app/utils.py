import re
from urllib.parse import urlparse, urlunparse

def normalize_url(url: str) -> str:
    # убираем трекинговые параметры типа utm_*, ref, etc.
    try:
        p = urlparse(url)
        # очищаем query
        clean_query = re.sub(r"(&|^)(utm_[^=&]+|ref|referrer|fbclid)=[^&]*", "", p.query)
        clean_query = re.sub(r"^&|&$", "", clean_query)
        return urlunparse((p.scheme, p.netloc, p.path, p.params, clean_query, p.fragment))
    except Exception:
        return url
