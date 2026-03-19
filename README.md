# neo4j-power-qa-system

项目6：基于知识图谱（Neo4j）的智能问答系统

## 覆盖能力
- 结构化/非结构化数据清洗
- BiLSTM+CRF 实体识别（工程接口）
- BERT 关系抽取（工程接口）
- 意图识别
- 实体/关系写入 Neo4j
- 基于图谱关系问答

## 运行步骤
```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt

python scripts/build_dataset.py --raw data/seed/raw_qa.csv --out data/processed/kg_qa.csv
python scripts/seed_neo4j.py --data data/processed/kg_qa.csv
python -m uvicorn npqa.api.app:app --reload --app-dir src --port 8050
```

## 环境变量
- `NEO4J_URI` (default: bolt://localhost:7687)
- `NEO4J_USER` (default: neo4j)
- `NEO4J_PASSWORD` (default: neo4j)

## API
- `GET /health`
- `POST /qa`

示例请求：
```json
{
  "query": "变压器跳闸后怎么快速处置？"
}
```
