from dataclasses import dataclass
from typing import List, Set, Dict, Any


@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""


class ForwardChainingEngine:

    # Initialize with rules and empty fact set
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.fired_rules: List[Rule] = []
        self.trace: List[Dict[str, Any]] = []

    # assert initial facts into working memory
    def assert_facts(self, initial: List[str]) -> None:
        """Store initial facts into the working memory."""
        self.facts.update(initial)

    # add_facts method for compatibility with main.py
    def add_facts(self, facts: List[str]) -> None:
        """Alternative method name for assert_facts for compatibility with main.py"""
        self.assert_facts(facts)

    # check if a rule can fire
    def can_fire(self, rule: Rule) -> bool:
        """Return True if all antecedents are true and consequent not yet known."""
        all_antecedents_met = all(
            antecedent in self.facts for antecedent in rule.antecedents
        )
        consequent_not_known = rule.consequent not in self.facts
        return all_antecedents_met and consequent_not_known

    # forward chaining loop with priority handling
    def run(self) -> None:
        """Implement the forward chaining loop with priority handling."""
        print("Starting forward chaining inference...")
        new_fact_added = True
        iteration = 0

        while new_fact_added:
            new_fact_added = False
            iteration += 1
            print(f"\n--- Iteration {iteration} ---")

            eligible_rules = []
            for rule in self.rules:
                if self.can_fire(rule) and rule not in self.fired_rules:
                    eligible_rules.append(rule)
                    print(f"Eligible: {rule.name} (priority: {rule.priority})")

            if not eligible_rules:
                print("No more eligible rules to fire.")
                break

            eligible_rules.sort(key=lambda r: r.priority, reverse=True)
            highest_priority = eligible_rules[0].priority
            rules_to_fire = [
                r for r in eligible_rules if r.priority == highest_priority
            ]

            print(
                f"Firing {len(rules_to_fire)} rule(s) with priority {highest_priority}"
            )

            for rule in rules_to_fire:
                print(f"Firing rule: {rule.name}")
                self.facts.add(rule.consequent)
                self.fired_rules.append(rule)
                new_fact_added = True

                self.trace.append(
                    {
                        "rule": rule.name,
                        "new_fact": rule.consequent,
                        "fired_rules_count": len(self.fired_rules),
                        "iteration": iteration,
                    }
                )

        print(
            f"\nInference complete. Total facts: {len(self.facts)}, Fired rules: {len(self.fired_rules)}"
        )

    # extract conclusions
    def conclusions(self) -> Dict[str, List[str]]:
        """Return separated results (recommendations, specs, other facts)."""
        recommendations = []
        specs = []
        other_facts = []

        for fact in self.facts:
            if fact.startswith("recommend_"):
                recommendations.append(fact.replace("recommend_", ""))
            elif fact.startswith("spec_"):
                specs.append(fact.replace("spec_", ""))
            else:
                other_facts.append(fact)

        return {
            "recommendations": recommendations,
            "specifications": specs,
            "other_facts": other_facts,
        }
