from src.database import get_events, get_crossings
from src.risk_engine import assess_crossing


def generate_recommendation(crossing_id):

    valid_crossings = [
        crossing["crossing_id"]
        for crossing in get_crossings()
    ]

    if crossing_id not in valid_crossings:
        raise ValueError("Invalid crossing ID.")

    assessment = assess_crossing(crossing_id)
    events = get_events(crossing_id)

    score = assessment["safety_score"]
    failures = assessment["recurring_failures"]

    recommendations = []

    # Check for high recorded risk
    if score < 70:
        recommendations.append(
            "High recorded risk detected. "
            "Recommend a prioritized safety review."
        )

    # Check for recurring equipment failures
    for equipment_id, count in failures.items():
        recommendations.append(
            f"Equipment {equipment_id} has experienced "
            f"{count} recorded malfunctions. "
            "Recommend a qualified maintenance review."
        )

    # Review active equipment incidents
    active_events = [
        event for event in events
        if event["status"] == "Active"
    ]

    for event in active_events:
        equipment = event["equipment_id"]
        event_type = event["event_type"]

        if event_type == "Signal malfunction":
            message = (
                f"Recommend reviewing warning signal {equipment}."
            )

        elif event_type == "Communication failure":
            message = (
                f"Recommend reviewing communication systems "
                f"for equipment {equipment}."
            )

        elif event_type == "Gate malfunction":
            message = (
                f"Recommend a maintenance inspection review "
                f"for gate {equipment}."
            )

        elif event_type == "Collision reported":
            message = (
                "Recommend reviewing the recorded collision "
                "with qualified safety personnel."
            )

        else:
            continue

        if message not in recommendations:
            recommendations.append(message)

    # No active concerns or recurring failures
    if not recommendations:
        recommendations.append(
            "No active incidents or recurring failures detected. "
            "Continue routine monitoring."
        )

    return recommendations 
