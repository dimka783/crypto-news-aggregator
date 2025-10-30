from dataclasses import dataclass

@dataclass(frozen=True)
class Source:
    key: str
    title: str
    rss: str

# Базовый список RSS‑источников по крипте
SOURCES = [
    Source("coindesk", "CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
    Source("cointelegraph", "CoinTelegraph", "https://cointelegraph.com/rss"),
    Source("theblock", "The Block", "https://www.theblock.co/rss"),
    Source("decrypt", "Decrypt", "https://decrypt.co/feed"),
    Source("binance", "Binance Blog", "https://www.binance.com/en/blog/rss"),
    Source("messari", "Messari Research", "https://messari.io/rss"),
    # Можно расширить списком локальных/нишевых медиа
]
