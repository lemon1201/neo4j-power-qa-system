import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))

import argparse
import os
import pandas as pd

from npqa.kg.neo4j_store import Neo4jStore

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed/kg_qa.csv")
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    triples = []
    for _, r in df.iterrows():
        triples.append({"head": str(r["head"]), "relation": str(r["relation"]), "tail": str(r["tail"])})

    store = Neo4jStore(
        os.getenv("NEO4J_URI", "bolt://localhost:7687"),
        os.getenv("NEO4J_USER", "neo4j"),
        os.getenv("NEO4J_PASSWORD", "neo4j"),
    )
    store.upsert_triples(triples)
    store.close()
    print(f"seeded triples: {len(triples)}")
