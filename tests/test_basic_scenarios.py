import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kb_loader import load_rules
from engine import ForwardChainingEngine


def run_test(test_name, facts, expected_recommendations=None, expected_specs=None):
    """Helper function to run a test case"""
    print(f"\n{'='*60}")
    print(f"TEST: {test_name}")
    print(f"{'='*60}")

    # Load rules from the correct path
    kb_path = os.path.join("kb", "laptop_rules.json")
    rules = load_rules(kb_path)
    engine = ForwardChainingEngine(rules)
    engine.add_facts(facts)

    print(f"Input facts: {facts}")
    engine.run()

    conclusions = engine.conclusions()

    print("\nRESULTS:")
    print(f"Recommendations: {conclusions['recommendations']}")
    print(f"Specifications: {conclusions['specifications']}")
    print(f"Other facts: {conclusions['other_facts']}")
    print(f"Fired rules: {len(engine.fired_rules)}")

    # Verify expectations
    if expected_recommendations:
        for expected in expected_recommendations:
            if expected in conclusions["recommendations"]:
                print(f"✅ PASS: Expected recommendation '{expected}' found")
            else:
                print(f"❌ FAIL: Expected recommendation '{expected}' not found")

    if expected_specs:
        for expected in expected_specs:
            if expected in conclusions["specifications"]:
                print(f"✅ PASS: Expected spec '{expected}' found")
            else:
                print(f"❌ FAIL: Expected spec '{expected}' not found")

    return conclusions


def test_premium_ultrabook():
    """Test premium ultrabook recommendation"""
    facts = ["budget_high", "portable", "long_battery"]
    return run_test(
        "Premium Ultrabook", facts, expected_recommendations=["premium_ultrabook"]
    )


def test_budget_student():
    """Test budget student laptop"""
    facts = ["budget_low", "office_only", "portable"]
    return run_test(
        "Budget Student Laptop", facts, expected_recommendations=["budget_ultrabook"]
    )


def test_gaming_scenarios():
    """Test different gaming scenarios"""
    # Mid-range gaming
    facts1 = ["gaming", "budget_medium"]
    run_test("Mid-range Gaming", facts1, ["midrange_gaming_laptop"])

    # High-end gaming
    facts2 = ["gaming", "budget_high"]
    run_test("High-end Gaming", facts2, ["high_end_gaming_laptop"])


def test_creative_work():
    """Test creative work specifications"""
    facts = ["creative_work", "portable", "large_screen"]
    return run_test(
        "Creative Work Requirements",
        facts,
        expected_specs=["ram_16_plus", "display_15_plus_color_accurate"],
    )


def test_travel_requirements():
    """Test travel-related specifications"""
    facts = ["travel_often", "long_battery"]
    return run_test("Travel Requirements", facts, expected_specs=["battery_60wh_plus"])


def test_os_preferences():
    """Test OS preference rules"""
    # macOS
    facts1 = ["pref_os_macos"]
    run_test("macOS Preference", facts1, expected_specs=["macos_required"])

    # Linux
    facts2 = ["pref_os_linux", "office_only"]
    run_test("Linux Preference", facts2, expected_specs=["linux_friendly_hw"])


def test_ai_requirements():
    """Test AI acceleration requirements"""
    facts = ["needs_ai_accel"]
    return run_test("AI Acceleration", facts, expected_specs=["gpu_with_tensor_cores"])


if __name__ == "__main__":
    print("🧪 RUNNING BASIC TEST SCENARIOS")
    test_premium_ultrabook()
    test_budget_student()
    test_gaming_scenarios()
    test_creative_work()
    test_travel_requirements()
    test_os_preferences()
    test_ai_requirements()
    print("\n🎯 Basic test scenarios completed!")
