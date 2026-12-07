from src.database import add_event, get_crossings

EVENT_TYPES = {
    "Signal malfunction": 10,
    "Communication failure": 15,
    "Gate malfunction": 20,
    "Collision reported": 30
} 

def process_event(crossing_id, equipment_id, event_type, description=""):

    valid_crossings = [
        crossing["crossing_id"]
        for crossing in get_crossings()
    ]

    # Validate crossing
    if crossing_id not in valid_crossings:
        raise ValueError("Invalid crossing ID.")

    # Validate equipment ID
    if not equipment_id.strip():
        raise ValueError("Equipment ID is required.")

    # Validate event type
    if event_type not in EVENT_TYPES:
        raise ValueError("Invalid event type.")

    # Store the validated event
    return add_event(
        crossing_id,
        equipment_id.strip(),
        event_type,
        description.strip()
    ) 