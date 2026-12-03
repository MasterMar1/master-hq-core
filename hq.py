"""Offline task planning prototype; no model calls or external actions."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROUTES = {"research": "nova", "ads": "mark", "build": "wozni",
          "creative": "walty", "sales": "hormoz", "operations": "timy",
          "security": "kevin", "video": "thelma"}

def agents():
    return json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))

def plan(category, objective):
    if category not in ROUTES:
        raise ValueError("Unsupported or dormant department")
    if not isinstance(objective, str) or not objective.strip():
        raise ValueError("Objective required")
    specialist = "master-" + ROUTES[category]
    if not any(a["id"] == specialist and a["active"] for a in agents()):
        raise ValueError("Specialist unavailable")
    return {"mode": "offline-demo", "objective": objective.strip(),
            "steps": ["master-bruce", specialist, "master-bruce"],
            "external_actions": False, "status": "planned"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("agents")
    demo = sub.add_parser("demo")
    demo.add_argument("category", choices=sorted(ROUTES))
    demo.add_argument("objective")
    args = parser.parse_args()
    result = agents() if args.command == "agents" else plan(args.category, args.objective)
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
