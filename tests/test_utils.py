from app.utils import normalize_url

def test_normalize_url():
    url = "https://example.com/path?utm_source=abc&x=1#frag"
    clean = normalize_url(url)
    assert "utm_source" not in clean
    assert clean.startswith("https://example.com/path")
