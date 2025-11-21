from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "/Users/bujjamma/Downloads/laptop_advisor_project/kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    if input("Is your budget low?(y/n):").lower().startswith("y"):
        facts.append("low_budget")
    if input("Is your budget medium?(y/n):").lower().startswith("y"):
        facts.append("medium_budget")
    if input("Is your budget high?(y/n):").lower().startswith("y"):
        facts.append("high_budget")
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Will you use laptop for gaming? (y/n): ").lower().startswith("y"):
        facts.append("gaming")
    if input("Will you use laptop for creative work? (y/n): ").lower().startswith("y"):
        facts.append("creative_work")
    if input("Will you use laptop for only office work? (y/n): ").lower().startswith("y"):
        facts.append("office_work")
    if input("Will you prefer Windows_OS? (y/n): ").lower().startswith("y"):
        facts.append("pref_os_windows")
    if input("Will you prefer macos? (y/n): ").lower().startswith("y"):
        facts.append("prefer_os_macos")
    if input("Will you prefer linux_OS? (y/n): ").lower().startswith("y"):
        facts.append("prefer_os_linux")
    if input("Do you need ai acceleration? (y/n): ").lower().startswith("y"):
        facts.append("needs_ai_acceleration") 
    if input("will you prefer large screen ? (y/n): ").lower().startswith("y"):
        facts.append("needs_large_screen")                       
    if input("will you travel often ? (y/n): ").lower().startswith("y"):
        facts.append("travel_often")  
    return facts

def main():
    rules = load_rules(KB_PATH)
    engine = ForwardChainingEngine(rules)

    
    initial_facts = collect_initial_facts()
    for fact in initial_facts:
        engine.assert_fact(fact)

    
    engine.run()

    
    recs = [f for f in engine.facts if f.startswith("recommend:")]
    if recs:
        print("\nRecommended Laptop Types with Explanation:")
        for rec in recs:
            rec_name = rec.replace("recommend:", "")
            explanation = next(
                (t["rule"] for t in engine.trace if t["added_fact"] == rec),
                "Unknown"
            )
            print(f" - Recommendation: {rec_name}")
            print(f"   > Explanation: derived from rule '{explanation}'")
    else:
        print("\nNo direct recommendation produced.")

    engine.run()
    specs = [f for f in engine.facts if f.startswith("spec:")]
    if specs:
        print("\nSuggested Specifications:")
        for s in specs:
            print(" -", s.replace("spec:", ""))



if __name__ == "__main__":
    main()