# Crypto News Aggregator (Python)

Лёгкий агрегатор новостей по крипте из разных источников (RSS/APIs) с дедупликацией, фильтрами и экспортом в JSON/CSV/Markdown. Есть CLI и **опциональные** Telegram‑уведомления.

## ✨ Возможности
- Источники: CoinDesk, CoinTelegraph, The Block, Decrypt, Binance Blog, Messari (RSS) и др.
- Дедупликация по URL/заголовку + нормализация ссылок
- Фильтры: по ключевым словам, по периоду времени (последние N часов/дней), по источникам
- Экспорт: JSON, CSV, Markdown (лента за период)
- CLI с режимом разового сбора и «watch» (периодическая проверка)
- Telegram‑уведомления о новых релевантных статьях по ключевым словам (по желанию)

## 🚀 Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Разовый сбор новостей (последние 24 часа), экспорт в JSON и Markdown
python -m app.main fetch --hours 24 --out-json news.json --out-md news.md

# Фильтр по ключевым словам (через запятую) и источникам
python -m app.main fetch --hours 24 --keywords bitcoin,ethereum,etf --sources coindesk,cointelegraph

# Режим мониторинга (обновлять каждые 10 минут) + уведомления в Telegram
export TELEGRAM_BOT_TOKEN=xxx
export TELEGRAM_CHAT_ID=xxx
python -m app.main watch --interval 600 --keywords airdrop,binance,solana --out-json last.json
```

## ⚙️ Аргументы CLI (основные)
```
fetch:
  --hours <int>            период, сколько часов назад смотреть (по умолчанию 24)
  --days <int>             альтернативно: сколько дней назад
  --keywords k1,k2,...     ключевые слова (lowercase, через запятую)
  --sources s1,s2,...      ограничить список источников
  --out-json <path>        сохранить JSON
  --out-csv  <path>        сохранить CSV
  --out-md   <path>        сохранить Markdown

watch:
  --interval <sec>         как часто опрашивать источники (по умолчанию 600)
  остальные аргументы такие же, как у fetch
```

## 🧩 Примечания
- Используются в основном RSS‑ленты (без API‑ключей).
- Проект аккуратно обрабатывает даты (RFC822/ISO8601) и нормализует timezones.
- Для Telegram уведомлений достаточно задать `TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID`.
- Для расширения добавляйте новые источники в `app/sources.py`.

## 📄 Лицензия
MIT
