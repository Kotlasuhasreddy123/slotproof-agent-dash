"""Choose one conference session with a checkable schedule."""

import argparse
import os
from datetime import datetime

# Synthetic examples. Times are local, on the same day.
SESSIONS = [
    ("A1", "Agent Tool Design Lab", "agents", "16:00", "16:25", "Forum"),
    ("A2", "Agent Evaluation Clinic", "agents", "16:20", "16:40", "Forum"),
    ("A3", "Agents in Production", "agents", "16:30", "16:55", "Expo"),
    ("A4", "Agent Debugging Demo", "agents", "16:30", "16:50", "Forum"),
    ("M1", "ML Model Monitoring", "ml", "16:05", "16:30", "Forum"),
]
WALK = {("Forum", "Expo"): 12, ("Expo", "Forum"): 12}


def minutes(value):
    timestamp = datetime.strptime(value, "%H:%M")
    return timestamp.hour * 60 + timestamp.minute


def walk_time(origin, destination):
    return 0 if origin == destination else WALK[(origin, destination)]


def evaluate(topic, free_at, origin, due_at, destination):
    """Check same-day arrival and exit against the sample catalog."""
    free, due = minutes(free_at), minutes(due_at)
    if due <= free:
        raise ValueError("The next commitment must be later on the same day.")
    if {origin, destination} - {"Forum", "Expo"} or topic not in {"agents", "ml"}:
        raise ValueError("Use the sample topics agents or ml and venues Forum or Expo.")
    rows = []
    for code, name, category, start, end, venue in SESSIONS:
        if category != topic:
            continue
        incoming, outgoing = walk_time(origin, venue), walk_time(venue, destination)
        before = minutes(start) - (free + incoming)
        after = due - (minutes(end) + outgoing)
        rows.append({
            "id": code, "name": name, "time": f"{start}-{end}", "venue": venue,
            "in_walk": incoming, "out_walk": outgoing, "arrival_margin": before,
            "exit_margin": after, "fits": min(before, after) >= 0,
        })
    feasible = [row for row in rows if row["fits"]]
    best = max(feasible, key=lambda row: min(row["arrival_margin"], row["exit_margin"]), default=None)
    return best, rows


DEMO = {
    "fit": "Find an agents session. I am free at 16:10 at Forum and must be at Expo by 17:00.",
    "tight": "Find an agents session. I am free at 16:10 at Forum and must be at Expo by 16:45.",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--demo", choices=DEMO)
    modes.add_argument("--ask", help="Provide topic, free time and venue, and next commitment time and venue.")
    modes.add_argument("--check", action="store_true", help="Verify schedule logic without AWS.")
    args = parser.parse_args()
    if args.check:
        best, _ = evaluate("agents", "16:10", "Forum", "17:00", "Expo")
        assert best["id"] == "A2" and best["exit_margin"] == 8
        best, rows = evaluate("agents", "16:10", "Forum", "16:45", "Expo")
        assert best is None and len(rows) == 4
        best, _ = evaluate("agents", "16:10", "Forum", "16:52", "Expo")
        assert best["id"] == "A2" and best["exit_margin"] == 0
        print("PASS: feasible, no fit, and exact arrival at next commitment.")
        return

    from strands import Agent, tool
    from strands.models import BedrockModel

    audit = []

    @tool
    def check_session_fit(topic: str, free_at: str, origin: str, due_at: str, destination: str) -> dict:
        """Check one same-day conference plan against the demo catalog.

        Args:
            topic: Exact topic, agents or ml.
            free_at: Local 24-hour HH:MM time when the attendee is free.
            origin: Exact starting venue, Forum or Expo.
            due_at: Local 24-hour HH:MM deadline at the next commitment.
            destination: Exact next venue, Forum or Expo.
        """
        best, rows = evaluate(topic, free_at, origin, due_at, destination)
        result = {"inputs": [topic, free_at, origin, due_at, destination], "best": best, "candidates": rows}
        audit.append(result)
        return result

    model_id = os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-lite-v1:0")
    region = os.getenv("BEDROCK_REGION", "us-east-1")
    prompt = args.ask or DEMO[args.demo]
    print(f"SlotProof | Synthetic conference schedule | {region} | {model_id}", flush=True)
    print(f"Attendee: {prompt}", flush=True)
    agent = Agent(
        model=BedrockModel(model_id=model_id, region_name=region, temperature=0, max_tokens=350),
        tools=[check_session_fit],
        callback_handler=None,
        system_prompt=(
            "Extract the attendee's constraints and call check_session_fit once. "
            "Ask for missing or unsupported values without guessing. "
            "The only topics are agents and ml. The only venues are Forum and Expo. "
            "After a tool result, briefly explain the best candidate or say no session fits. "
            "The program will render the tool result separately."
        ),
    )
    reply = agent(prompt)
    if not audit:
        print(reply)
        return
    result = audit[-1]
    if args.demo:
        expected_due = {"fit": "17:00", "tight": "16:45"}[args.demo]
        if len(audit) != 1 or result["inputs"] != ["agents", "16:10", "Forum", expected_due, "Expo"]:
            raise SystemExit("Demo tool inputs differed from the expected attendee constraints. Retry.")
    print("\nTool: check_session_fit")
    print("Parsed constraints:", " | ".join(result["inputs"]))
    best = result["best"]
    if best:
        print(f"Decision: {best['id']} {best['name']} | {best['time']} | {best['venue']}")
    else:
        print("Decision: No session fits both commitments.")
    print("\nCandidate | In/Out walk | Arrival margin | Exit margin | Fits")
    for row in result["candidates"]:
        print(
            f"{row['id']:9} | {row['in_walk']:2}/{row['out_walk']:2} min    | "
            f"{row['arrival_margin']:+3} min         | {row['exit_margin']:+3} min      | "
            f"{'YES' if row['fits'] else 'NO'}"
        )


if __name__ == "__main__":
    main()
