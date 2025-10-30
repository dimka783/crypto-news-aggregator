import argparse
from typing import List, Optional
from .fetcher import fetch_all, filter_time, filter_keywords, dedupe
from .exporters import to_json, to_csv, to_markdown
from .notify import notify_telegram

def run_once(hours: Optional[int], days: Optional[int], keywords: Optional[str], sources: Optional[str]):
    items = fetch_all(selected=sources.split(',') if sources else None)
    items = filter_time(items, hours=hours, days=days)
    items = dedupe(items)
    items = filter_keywords(items, keywords.split(',') if keywords else None)
    return items

def main():
    p = argparse.ArgumentParser(description="Crypto News Aggregator")
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fetch")
    f.add_argument("--hours", type=int, default=24)
    f.add_argument("--days", type=int)
    f.add_argument("--keywords")
    f.add_argument("--sources")
    f.add_argument("--out-json")
    f.add_argument("--out-csv")
    f.add_argument("--out-md")

    w = sub.add_parser("watch")
    w.add_argument("--interval", type=int, default=600)
    w.add_argument("--hours", type=int, default=6)
    w.add_argument("--keywords")
    w.add_argument("--sources")
    w.add_argument("--out-json")
    w.add_argument("--out-csv")
    w.add_argument("--out-md")

    args = p.parse_args()

    if args.cmd == "fetch":
        items = run_once(args.hours, args.days, args.keywords, args.sources)
        if args.out_json: to_json(items, args.out_json)
        if args.out_csv:  to_csv(items, args.out_csv)
        if args.out_md:   to_markdown(items, args.out_md, title="Crypto News Digest")
        for i in items[:15]:
            print(f"[{i.source_title}] {i.title} -> {i.link}")
    else:
        import time
        last_links = set()
        while True:
            try:
                items = run_once(args.hours, None, args.keywords, args.sources)
                # найдём новые (по ссылке)
                new_items = [i for i in items if str(i.link) not in last_links]
                # обновим кэш ссылок
                last_links = set(str(i.link) for i in items)
                if new_items:
                    if args.out_json: to_json(items, args.out_json)
                    if args.out_csv:  to_csv(items, args.out_csv)
                    if args.out_md:   to_markdown(items, args.out_md, title="Crypto News Digest")
                    notify_telegram(new_items)
                    print(f"+{len(new_items)} new items")
                else:
                    print("no new items")
            except KeyboardInterrupt:
                print("Bye!"); break
            except Exception as e:
                print(f"[warn] {e}")
            time.sleep(max(60, args.interval))

if __name__ == "__main__":
    main()
