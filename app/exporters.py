from __future__ import annotations
import json
import csv
from typing import List, Optional
from datetime import timezone
from .models import NewsItem

def to_json(items: List[NewsItem], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump([i.model_dump(mode="json") for i in items], f, ensure_ascii=False, indent=2)

def to_csv(items: List[NewsItem], path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "title", "link", "published", "tags", "summary"]) 
        for i in items:
            w.writerow([i.source_title, i.title, str(i.link), i.published.isoformat(), ",".join(i.tags or []), (i.summary or "").replace("\n"," ")])

def to_markdown(items: List[NewsItem], path: str, title: Optional[str] = None) -> None:
    with open(path, "w", encoding="utf-8") as f:
        if title:
            f.write(f"# {title}\n\n")
        for i in items:
            ts = i.published.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            tags = f" — _{', '.join(i.tags)}_" if i.tags else ""
            f.write(f"- **{i.source_title}** · {ts}{tags}: [{i.title}]({i.link})\n")
            if i.summary:
                f.write(f"  \n  {i.summary[:300]}...\n")
        f.write("\n")
