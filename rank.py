#!/usr/bin/env python3
import argparse
from pathlib import Path

from ranker.rank import rank_to_csv


def main():
    p = argparse.ArgumentParser(description="Rank candidates and write a valid submission CSV.")
    p.add_argument("--candidates", required=True, help="Path to candidates.jsonl or candidates.jsonl.gz")
    p.add_argument("--jd", default=None, help="Optional JD file path (unused; JD is embedded in the scorer).")
    p.add_argument("--out", required=True, help="Output CSV path (team_xxx.csv recommended for submission)")
    p.add_argument("--participant-id", default="team_xxx", help="Used only to fill filename stem in reasoning/debug; does not affect CSV validation")
    p.add_argument("--top-k", type=int, default=100, help="Number of rows to output (must be 100 for validator)")
    args = p.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    rank_to_csv(
        candidates_path=args.candidates,
        out_csv_path=str(out_path),
        top_k=args.top_k,
    )


if __name__ == "__main__":
    main()

