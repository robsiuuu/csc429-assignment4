from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"


def collect_initial_facts():
    facts = []
    print("\nPlease answer the following questions:")

    # Budget questions
    budget = input("What is your budget? (low/medium/high): ").lower()
    if budget in ["low", "medium", "high"]:
        facts.append(f"budget_{budget}")

    # Feature questions
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Do you need gaming performance? (y/n): ").lower().startswith("y"):
        facts.append("gaming")
    if (
        input("Do you do creative work (video/photo/design)? (y/n): ")
        .lower()
        .startswith("y")
    ):
        facts.append("creative_work")
    if input("Is this mainly for office work only? (y/n): ").lower().startswith("y"):
        facts.append("office_only")
    if input("Do you need AI acceleration? (y/n): ").lower().startswith("y"):
        facts.append("needs_ai_accel")
    if input("Do you prefer a large screen? (y/n): ").lower().startswith("y"):
        facts.append("large_screen")
    if input("Do you travel often? (y/n): ").lower().startswith("y"):
        facts.append("travel_often")

    # OS preference
    os_pref = input("Preferred OS? (windows/macos/linux): ").lower()
    if os_pref in ["windows", "macos", "linux"]:
        facts.append(f"pref_os_{os_pref}")

    return facts


def main():
    print("=== Laptop Recommendation Expert System ===")

    try:
        # Load rules
        print("Loading rules from knowledge base...")
        rules = load_rules(KB_PATH)
        print(f"Loaded {len(rules)} rules")

        # Collect facts from user
        facts = collect_initial_facts()
        print(f"\nCollected facts: {facts}")

        # Create inference engine
        engine = ForwardChainingEngine(rules)
        engine.add_facts(facts)

        # Run inference
        print("\nRunning inference...")
        engine.run()

        # Display results
        print("\n=== RESULTS ===")
        conclusions = engine.conclusions()

        if conclusions["recommendations"]:
            print("RECOMMENDATIONS:")
            for rec in conclusions["recommendations"]:
                print(f"  - {rec}")
        else:
            print("No specific recommendations could be determined.")

        if conclusions["specifications"]:
            print("\nSPECIFICATIONS:")
            for spec in conclusions["specifications"]:
                print(f"  - {spec}")

        print(f"\nExplanation: Fired {len(engine.fired_rules)} rules")
        for rule in engine.fired_rules:
            print(f"  - {rule.name}: {rule.antecedents} → {rule.consequent}")

    except FileNotFoundError:
        print(f"Error: Knowledge base file not found at {KB_PATH}")
    except Exception as e:
        print(f"Error during execution: {e}")


if __name__ == "__main__":
    main()
