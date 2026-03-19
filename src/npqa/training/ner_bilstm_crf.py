from __future__ import annotations

# 占位实现：保留 BiLSTM+CRF 的工程接口（便于替换为真实训练代码）
from typing import List, Dict


def train_bilstm_crf(train_path: str, out_dir: str) -> None:
    # 真实项目中这里接入 torch + CRF 训练与模型保存
    with open(f"{out_dir}/ner_model.placeholder", "w", encoding="utf-8") as f:
        f.write(f"trained_from={train_path}\n")


def predict_entities(text: str) -> List[Dict[str, str]]:
    # 简化规则占位，后续替换为 BiLSTM+CRF 推理
    ents = []
    keywords = ["变压器", "线路", "开关", "故障", "跳闸", "保护装置"]
    for k in keywords:
        if k in text:
            ents.append({"text": k, "type": "EQUIPMENT"})
    return ents
