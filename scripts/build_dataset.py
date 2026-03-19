import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))

import argparse
from npqa.data_processing.etl import build_kg_text_dataset

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", default="data/seed/raw_qa.csv")
    parser.add_argument("--out", default="data/processed/kg_qa.csv")
    args = parser.parse_args()
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    build_kg_text_dataset(args.raw, args.out)
    print(f"dataset built: {args.out}")
