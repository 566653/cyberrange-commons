"""Safe deterministic scenario validator and scorer; never executes scenario content."""
import json
from pathlib import Path

REQUIRED = {"id","title","level","learning_objectives","events","questions"}

def load_scenario(path):
    try: data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc: raise ValueError("Invalid scenario JSON") from exc
    if not isinstance(data, dict) or REQUIRED - set(data): raise ValueError("Scenario is missing required fields")
    if not isinstance(data["events"], list) or not all(isinstance(e, dict) for e in data["events"]):
        raise ValueError("events must be a list of objects")
    if not isinstance(data["questions"], list) or not all(isinstance(q, dict) for q in data["questions"]):
        raise ValueError("questions must be a list of objects")
    if any("command" in e or "payload" in e for e in data["events"]):
        raise ValueError("Executable commands or payloads are not permitted")
    return data

def run_scenario(scenario, answers=None):
    answers = answers or {}
    results, score, maximum = [], 0, 0
    for question in scenario["questions"]:
        qid = str(question["id"])
        accepted = {str(v).strip().casefold() for v in question.get("accepted", [])}
        submitted = {str(v).strip().casefold() for v in answers.get(qid, [])}
        points = int(question.get("points", 1))
        earned = points if accepted and accepted & submitted else 0
        score += earned; maximum += points
        results.append({"question_id":qid,"prompt":question["prompt"],"points_earned":earned,
                        "points_available":points,"feedback":question.get("explanation","Review the evidence.")})
    return {"scenario_id":scenario["id"],"title":scenario["title"],"synthetic_events":len(scenario["events"]),
            "score":score,"maximum_score":maximum,"results":results,
            "safety_note":"Synthetic data only; no external systems contacted."}

def list_scenarios(directory):
    return [{"id":s["id"],"title":s["title"],"path":str(p)}
            for p in sorted(Path(directory).glob("*.json")) for s in [load_scenario(p)]]
