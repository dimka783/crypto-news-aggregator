from __future__ import annotations
import feedparser
from typing import Iterable, List, Dict
from datetime import datetime, timedelta, timezone
from dateutil import parser as dtp
from .sources import SOURCES, Source
from .models import NewsItem
from .utils import normalize_url

def parse_datetime(entry) -> datetime | None:
    # поддержка разных форматов дат в RSS
    for key in ("published", "updated", "pubDate"):
        v = getattr(entry, key, None) or entry.get(key) if isinstance(entry, dict) else None
        if v:
            try:
                return dtp.parse(v).astimezone(timezone.utc)
            except Exception:
                pass
    # feedparser может парсить в 'published_parsed'
    if getattr(entry, 'published_parsed', None):
        try:
            return datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
        except Exception:
            pass
    return None

def fetch_source(src: Source) -> List[NewsItem]:
    feed = feedparser.parse(src.rss)
    items: List[NewsItem] = []
    for e in feed.entries:
        title = (e.title or "").strip()
        link = normalize_url((e.link or "").strip())
        dt = parse_datetime(e) or datetime.now(timezone.utc)
        summary = (getattr(e, 'summary', None) or getattr(e, 'description', None) or None)
        if summary:
            summary = summary.strip()
        tags = None
        if getattr(e, 'tags', None):
            try:
                tags = [t.term for t in e.tags if getattr(t, 'term', None)]
            except Exception:
                pass
        try:
            item = NewsItem(
                source_key=src.key,
                source_title=src.title,
                title=title,
                link=link,
                published=dt,
                summary=summary,
                tags=tags
            )
            items.append(item)
        except Exception:
            continue
    return items

def fetch_all(selected: Iterable[str] | None = None) -> List[NewsItem]:
    keys = set(k.lower() for k in selected) if selected else None
    out: List[NewsItem] = []
    for s in SOURCES:
        if keys and s.key not in keys:
            continue
        out.extend(fetch_source(s))
    return out

def filter_time(items: List[NewsItem], hours: int | None = None, days: int | None = None) -> List[NewsItem]:
    if not hours and not days:
        return items
    now = datetime.now(timezone.utc)
    delta = timedelta(hours=hours or 0) + timedelta(days=days or 0)
    cutoff = now - delta
    return [i for i in items if i.published >= cutoff]

def filter_keywords(items: List[NewsItem], keywords: Iterable[str] | None) -> List[NewsItem]:
    if not keywords:
        return items
    kws = [k.strip().lower() for k in keywords if k.strip()]
    def hit(x: NewsItem) -> bool:
        blob = " ".join([x.title or "", x.summary or ""]).lower()
        return any(k in blob for k in kws)
    return [i for i in items if hit(i)]

def dedupe(items: List[NewsItem]) -> List[NewsItem]:
    seen: Dict[str, NewsItem] = {}
    seen_titles: Dict[str, NewsItem] = {}
    out: List[NewsItem] = []
    for it in sorted(items, key=lambda x: x.published, reverse=True):
        if it.link in seen:
            continue
        if it.title.lower() in seen_titles:
            continue
        seen[it.link] = it
        seen_titles[it.title.lower()] = it
        out.append(it)
    return out
