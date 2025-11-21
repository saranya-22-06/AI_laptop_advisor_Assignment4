from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.fired: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    
    def assert_fact(self, fact: str):
        
        self.facts.add(fact)

    
    def assert_facts(self, initial: List[str]):
       
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        
        if rule.name in self.fired:
            return False
        if not set(rule.antecedents).issubset(self.facts):
            return False
        if rule.consequent in self.facts:
            return False
        return True

    def run(self):
        while True:
            
            candidates = [r for r in self.rules if self.can_fire(r)]
            if not candidates:
                break
            
            candidates.sort(key=lambda r: r.priority, reverse=True)
            rule = candidates[0]
            
            self.facts.add(rule.consequent)
            self.fired.add(rule.name)
            self.trace.append({
                "rule": rule.name,
                "added_fact": rule.consequent,
                "antecedents": rule.antecedents
            })

    def conclusions(self) -> Dict[str, List[str]]:
        recommendations = []
        specs = []
        others = []

        for f in self.facts:
            if f.startswith("recommend:"):
                recommendations.append(f.replace("recommend:", ""))
            elif f.startswith("spec:"):
                specs.append(f.replace("spec:", ""))
            else:
                others.append(f)

        return {
            "recommendations": sorted(recommendations),
            "specs": sorted(specs),
            "other_facts": sorted(others),
            "trace": self.trace
        }
