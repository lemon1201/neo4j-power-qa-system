from __future__ import annotations

import pandas as pd


def clean_text(s: str) -> str:
    if not isinstance(s, str):
        return ""
    return " ".join(s.replace("\n", " ").replace("\t", " ").split())


def build_kg_text_dataset(raw_csv: str, out_csv: str) -> None:
    df = pd.read_csv(raw_csv)
    for c in ["text", "intent", "head", "relation", "tail"]:
        if c in df.columns:
            df[c] = df[c].fillna("").map(clean_text)
    df = df.drop_duplicates()
    df.to_csv(out_csv, index=False)
