#!/usr/bin/env python3
"""Estimate monthly cost and capacity for an LLM-backed feature."""
import argparse


def estimate(requests_per_day, input_tokens, output_tokens, input_price, output_price,
             peak_factor=3.0, avg_latency=5.0, cache_hit_rate=0.0, cache_discount=0.9,
             retry_rate=0.0):
    effective_input = input_tokens * (1 - cache_hit_rate * cache_discount)
    per_request = (effective_input * input_price + output_tokens * output_price) / 1_000_000
    per_request *= 1 + retry_rate
    daily = per_request * requests_per_day
    avg_rps = requests_per_day / 86_400
    peak_rps = avg_rps * peak_factor
    return {
        "cost_per_request": per_request,
        "daily_cost": daily,
        "monthly_cost": daily * 30,
        "avg_rps": avg_rps,
        "peak_rps": peak_rps,
        "peak_concurrency": max(1, round(peak_rps * avg_latency + 0.4999)),
        "peak_tokens_per_minute": peak_rps * 60 * (input_tokens + output_tokens) * (1 + retry_rate),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--requests-per-day", type=float, required=True)
    p.add_argument("--input-tokens", type=float, required=True)
    p.add_argument("--output-tokens", type=float, required=True)
    p.add_argument("--input-price", type=float, required=True, help="USD per 1M input tokens")
    p.add_argument("--output-price", type=float, required=True, help="USD per 1M output tokens")
    p.add_argument("--peak-factor", type=float, default=3.0)
    p.add_argument("--avg-latency", type=float, default=5.0, help="seconds per request")
    p.add_argument("--cache-hit-rate", type=float, default=0.0)
    p.add_argument("--cache-discount", type=float, default=0.9)
    p.add_argument("--retry-rate", type=float, default=0.0)
    a = vars(p.parse_args())
    r = estimate(**a)
    print(f"Cost per request:      ${r['cost_per_request']:.4f}")
    print(f"Daily cost:            ${r['daily_cost']:,.2f}")
    print(f"Monthly cost (30d):    ${r['monthly_cost']:,.2f}")
    print(f"Average requests/sec:  {r['avg_rps']:.2f}")
    print(f"Peak requests/sec:     {r['peak_rps']:.2f}")
    print(f"Concurrent requests at peak: {r['peak_concurrency']}")
    print(f"Peak tokens/minute:    {r['peak_tokens_per_minute']:,.0f}")


if __name__ == "__main__":
    main()
