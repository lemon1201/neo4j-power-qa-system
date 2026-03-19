from __future__ import annotations

from typing import Dict

from npqa.training.ner_bilstm_crf import predict_entities


def build_answer(query: str, intent: str, entity_results, kg_records) -> str:
    if not entity_results:
        return f"识别场景：{intent}。未识别到关键实体，建议补充设备/故障关键词。"

    if not kg_records:
        ent = entity_results[0]["text"]
        return f"识别场景：{intent}。实体[{ent}]暂无图谱关联结果，建议查看标准处置预案。"

    lines = [f"识别场景：{intent}。推荐处置关系："]
    for r in kg_records:
        lines.append(f"- {r['head']} --{r['relation']}--> {r['tail']}")
    return "\n".join(lines)


def run_qa(query: str, intent_clf, neo_store) -> Dict:
    intent = intent_clf.predict(query)
    entities = predict_entities(query)

    kg_records = []
    if entities:
        kg_records = neo_store.query_related(entities[0]["text"], limit=5)

    answer = build_answer(query, intent, entities, kg_records)
    return {"intent": intent, "entities": entities, "answer": answer}
