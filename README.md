# Redrob Ranker (validator-passing)

This repository generates a Redrob submission CSV for the Intelligent Candidate Discovery & Ranking Challenge.

## Run

Generate `submission.csv`:

```bash
python rank.py --candidates ./candidates.jsonl --out ./submission.csv
```

If you have the gzipped pool:

```bash
python rank.py --candidates ./candidates.jsonl.gz --out ./submission.csv
```

## Validate locally

```bash
python validate_submission.py submission.csv
```

## Notes
- Ranking is CPU-only and uses no network calls.
- Output is exactly 100 rows and uses monotonic non-increasing scores.
- `reasoning` is generated deterministically from candidate fields and Redrob behavioral signals.

