# LLM Cost & Capacity Calculator

Estimate the monthly cost and required request capacity of an LLM-backed feature before you ship it. Python 3.9+, no dependencies.

## Quick start

```bash
python cost_calculator.py \
  --requests-per-day 20000 \
  --input-tokens 1200 --output-tokens 300 \
  --input-price 3.00 --output-price 15.00 \
  --peak-factor 4 --avg-latency 6
```

Prices are **USD per 1 million tokens**. Get current prices from your provider; they change.

## Example output

```
Cost per request:      $0.0081
Daily cost:            $162.00
Monthly cost (30d):    $4,860.00
Average requests/sec:  0.23
Peak requests/sec:     0.93
Concurrent requests at peak: 6
Peak tokens/minute:    83,333
```

Use the last two lines to request quota from your provider early; quota increases take lead time.

## Options
| Flag | Meaning |
|---|---|
| `--cache-hit-rate` | Share of input tokens served from cache (0–1) |
| `--cache-discount` | Discount on cached input tokens (default 0.9) |
| `--retry-rate` | Share of requests retried (adds cost) |

## Test
```bash
python -m unittest discover tests
```

## License
MIT
