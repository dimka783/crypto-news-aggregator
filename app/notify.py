import os
import requests
from typing import List
from .models import NewsItem

BOT = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT = os.getenv("TELEGRAM_CHAT_ID")


def notify_telegram(items: List[NewsItem]) -> None:
    if not BOT or not CHAT or not items:
        return
    # отправим компактной пачкой
    text_lines = [f"\u2709\ufe0f {len(items)} новых материалов по фильтрам:"]
    for i in items[:10]:
        text_lines.append(f"• {i.source_title}: {i.title}\n{i.link}")
    text = "\n\n".join(text_lines)
    try:
        requests.post(f"https://api.telegram.org/bot{BOT}/sendMessage", json={"chat_id": CHAT, "text": text}, timeout=15)
    except Exception:
        pass
