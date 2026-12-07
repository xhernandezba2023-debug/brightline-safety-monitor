import pytest

from src.database import (
    get_crossings,
    seed_crossings,
    add_event,
    get_events,
    resolve_event,
    save_recommendation,
    get_recommendations,
    review_recommendation
)
def test_crossing_count():
    assert len(get_crossings()) == 5


def test_duplicate_crossings():
    seed_crossings()

    assert len(get_crossings()) == 5


def test_event_storage():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    events = get_events(1)

    assert len(events) == 1
    assert events[0]["event_id"] == event_id
    assert events[0]["equipment_id"] == "SIG-001"
    assert events[0]["status"] == "Active"


def test_event_resolution():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    resolve_event(event_id)

    events = get_events(1)

    assert len(events) == 1
    assert events[0]["status"] == "Resolved"


def test_recommendation_storage():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    save_recommendation(event_id, "Review warning signal.")

    records = get_recommendations(1)

    assert len(records) == 1
    assert records[0]["review_status"] == "Pending"
    assert records[0]["source"] == "Rule-based"


def test_recommendation_approval():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    rec_id = save_recommendation(
        event_id, "Review warning signal."
    )

    review_recommendation(rec_id, "Approved")

    assert get_recommendations(1)[0]["review_status"] == "Approved"


def test_recommendation_rejection():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    rec_id = save_recommendation(
        event_id, "Review warning signal."
    )

    review_recommendation(rec_id, "Rejected")

    assert get_recommendations(1)[0]["review_status"] == "Rejected"


def test_duplicate_recommendations():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    save_recommendation(event_id, "Review warning signal.")
    save_recommendation(event_id, "Review warning signal.")

    assert len(get_recommendations(1)) == 1


def test_review_cannot_be_overwritten():
    event_id = add_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    rec_id = save_recommendation(
        event_id, "Review warning signal."
    )

    review_recommendation(rec_id, "Approved")

    with pytest.raises(ValueError):
        review_recommendation(rec_id, "Rejected") 
     