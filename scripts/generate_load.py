#!/usr/bin/env python3
"""Generate HTTP load against the application for testing."""

import argparse
import concurrent.futures
import time

import httpx


def hit(client: httpx.Client, url: str, fail: bool = False) -> int:
    try:
        r = client.get(url, params={"fail": "true"} if fail else None, timeout=10.0)
        return r.status_code
    except Exception:
        return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--requests", type=int, default=100)
    parser.add_argument("--concurrency", type=int, default=10)
    parser.add_argument("--fail-ratio", type=float, default=0.0)
    parser.add_argument("--slow", action="store_true")
    args = parser.parse_args()

    path = "/api/slow" if args.slow else "/api/orders"
    url = args.base_url + path
    statuses = []
    with httpx.Client() as client:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
            futures = []
            for i in range(args.requests):
                fail = (i / max(args.requests, 1)) < args.fail_ratio
                futures.append(ex.submit(hit, client, url, fail))
            for f in concurrent.futures.as_completed(futures):
                statuses.append(f.result())

    from collections import Counter
    print("Status counts:", dict(Counter(statuses)))
    print(f"Total: {len(statuses)}")


if __name__ == "__main__":
    main()