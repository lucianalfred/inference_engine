import json
from typing import List, Dict, Any

class KnowledgeBase:
    def __init__(self, path='data/knowledge.json'):
        self.path = path
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception:
            data = {'facts': [], 'rules': [], 'inferences': []}
        self.data = data

    def save(self):
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def add_fact(self, fact: str, justification: Dict = None):
        if fact not in self.data['facts']:
            self.data['facts'].append(fact)
            if justification:
                self.data['inferences'].append({'conclusion': fact, 'justification': justification})
            self.save()

    def add_rule(self, rule: str):
        if rule not in self.data['rules']:
            self.data['rules'].append(rule)
            self.save()

    def get_facts(self) -> List[str]:
        return self.data['facts']

    def get_rules(self) -> List[str]:
        return self.data['rules']

    def add_inference(self, conclusion: str, justification: Dict):
        self.data.setdefault('inferences', [])
        self.data['inferences'].append({'conclusion': conclusion, 'justification': justification})
        self.save()