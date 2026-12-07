import pytest

from src.event_processor import process_event
from src.database import get_events


def test_valid_event():
    process_event(
        1, "SIG-001", "Signal malfunction", "Test event"
    )

    assert len(get_events(1)) == 1


def test_invalid_crossing():
    with pytest.raises(ValueError):
        process_event(999, "SIG-001", "Signal malfunction")


def test_empty_equipment_id():
    with pytest.raises(ValueError):
        process_event(1, "", "Signal malfunction")

    assert len(get_events(1)) == 0


def test_invalid_event_type():
    with pytest.raises(ValueError):
        process_event(1, "SIG-001", "Invalid event")

    assert len(get_events(1)) == 0


def test_equipment_id_whitespace():
    process_event(1, "  SIG-001  ", "Signal malfunction")

    assert get_events(1)[0]["equipment_id"] == "SIG-001" 
