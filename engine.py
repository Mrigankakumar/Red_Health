import json
from typing import List, Dict

class DiscountAllocator:
    def __init__(self, config: Dict):
        self.weights = config["weights"]
        self.min_discount = config["min"]
        self.max_discount = config["max"]

    def normalize(self, agents: List[Dict], key: str) -> List[float]:
        values = [agent[key] for agent in agents]
        min_val, max_val = min(values), max(values)
        if min_val == max_val:
            return [1.0 for _ in values]  # Equal scores
        return [(val - min_val) / (max_val - min_val) for val in values]

    def calculate_scores(self, agents: List[Dict]) -> List[float]:
        norm_scores = {}
        for attr in self.weights:
            norm_scores[attr] = self.normalize(agents, attr)
        scores = []
        for i in range(len(agents)):
            total = sum(self.weights[attr] * norm_scores[attr][i] for attr in self.weights)
            scores.append(total)
        return scores

    def allocate(self, kitty: float, agents: List[Dict]) -> List[Dict]:
        scores = self.calculate_scores(agents)
        base_allocation = kitty * 0.2  # 20% base equally distributed
        bonus_allocation = kitty - base_allocation

        per_agent_base = base_allocation / len(agents)
        total_score = sum(scores)
        allocations = []

        for i, agent in enumerate(agents):
            bonus = (scores[i] / total_score) * bonus_allocation if total_score > 0 else 0
            total_amount = per_agent_base + bonus
            total_amount = max(self.min_discount, min(self.max_discount, round(total_amount)))

            reason = self._generate_justification(agent)
            allocations.append({
                "id": agent["id"],
                "assignedDiscount": total_amount,
                "justification": reason
            })
        return allocations

    def _generate_justification(self, agent: Dict) -> str:
        reasons = []
        if agent["performanceScore"] > 85:
            reasons.append("excellent performance")
        if agent["seniorityMonths"] > 12:
            reasons.append("strong loyalty")
        if agent["targetAchievedPercent"] > 80:
            reasons.append("high target achievement")
        if agent["activeClients"] > 10:
            reasons.append("handling many active clients")
        return ", ".join(reasons) if reasons else "balanced contribution"

