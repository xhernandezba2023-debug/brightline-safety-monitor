from src.database import get_events
from src.event_processor import EVENT_TYPES


def calculate_safety_score(crossing_id):
    events = get_events(crossing_id)

    score = 100

    for event in events:
        if event["status"] == "Active":
            score -= EVENT_TYPES[event["event_type"]]

    return max(0, score) 

def classify_risk(score):
    if score >= 90:
        return "Low recorded risk"

    elif score >= 70:
        return "Needs attention"

    else:
        return "High risk" 

def detect_recurring_failures(crossing_id):
    events = get_events(crossing_id)

    equipment_counts = {}

    for event in events:
        equipment_id = event["equipment_id"]

        if event["event_type"] == "Collision reported":
            continue

        equipment_counts[equipment_id] = (
            equipment_counts.get(equipment_id, 0) + 1
        )

    recurring_failures = {}

    for equipment_id, count in equipment_counts.items():
        if count >= 2:
            recurring_failures[equipment_id] = count

    return recurring_failures 

def assess_crossing(crossing_id):
    score = calculate_safety_score(crossing_id)

    return {
        "crossing_id": crossing_id,
        "safety_score": score,
        "risk_level": classify_risk(score),
        "recurring_failures": detect_recurring_failures(crossing_id)
    } 
