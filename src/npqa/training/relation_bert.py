from __future__ import annotations

# 占位实现：保留 BERT 关系抽取接口
from typing import Dict


def train_relation_bert(train_path: str, out_dir: str) -> None:
    with open(f"{out_dir}/rel_model.placeholder", "w", encoding="utf-8") as f:
        f.write(f"trained_from={train_path}\n")


def extract_relation(head: str, text: str) -> Dict[str, str]:
    # 简化规则占位，后续替换真实 BERT RE
    if "导致" in text or "引起" in text:
        return {"head": head, "relation": "CAUSES", "tail": "故障"}
    return {"head": head, "relation": "RELATED_TO", "tail": "处置预案"}
