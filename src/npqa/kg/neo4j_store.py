from __future__ import annotations

from typing import List, Dict

from neo4j import GraphDatabase


class Neo4jStore:
    def __init__(self, uri: str, user: str, password: str):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def upsert_triples(self, triples: List[Dict[str, str]]):
        cypher = """
        MERGE (h:Entity {name:$head})
        MERGE (t:Entity {name:$tail})
        MERGE (h)-[r:REL {name:$rel}]->(t)
        """
        with self.driver.session() as sess:
            for tr in triples:
                sess.run(cypher, head=tr["head"], rel=tr["relation"], tail=tr["tail"])

    def query_related(self, entity: str, limit: int = 5):
        cypher = """
        MATCH (h:Entity {name:$entity})-[r:REL]->(t:Entity)
        RETURN h.name AS head, r.name AS relation, t.name AS tail
        LIMIT $limit
        """
        with self.driver.session() as sess:
            recs = sess.run(cypher, entity=entity, limit=limit)
            return [dict(r) for r in recs]
