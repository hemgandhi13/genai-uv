from __future__ import annotations

import argparse
import time

import requests


def time_url(url: str, timeout: int = 10) -> tuple[int, float]:
    t0 = time.perf_counter()
    r = requests.get(url, timeout=timeout)
    elapsed = time.perf_counter() - t0
    return r.status_code, elapsed


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Measure status and latency for a URL.")
    p.add_argument("url", help="URL to fetch (e.g., https://httpbin.org/get)")
    p.add_argument("--timeout", type=int, default=10, help="Request timeout seconds")
    args = p.parse_args()

    status, secs = time_url(args.url, args.timeout)
    print(f"Status: {status} | Latency: {secs:.3f}s")
