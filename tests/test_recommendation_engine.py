import pytest

from src.event_processor import process_event
from src.recommendation_engine import generate_recommendation


def test_no_incidents():
    recommendations = generate_recommendation(1)

    assert any(
        "routine monitoring" in message
        for message in recommendations
    )


def test_signal_recommendation():
    process_event(1, "SIG-001", "Signal malfunction")

    recommendations = generate_recommendation(1)

    assert any(
        "warning signal SIG-001" in message
        for message in recommendations
    )


def test_communication_recommendation():
    process_event(1, "SIG-002", "Communication failure")

    recommendations = generate_recommendation(1)

    assert any(
        "communication systems" in message
        for message in recommendations
    )


def test_recurring_failure_recommendation():
    process_event(1, "SIG-001", "Signal malfunction")
    process_event(1, "SIG-001", "Signal malfunction")

    recommendations = generate_recommendation(1)

    assert any(
        "2 recorded malfunctions" in message
        for message in recommendations
    )


def test_high_risk_recommendation():
    process_event(1, "GATE-001", "Gate malfunction")
    process_event(1, "GATE-002", "Gate malfunction")

    recommendations = generate_recommendation(1)

    assert any(
        "High recorded risk" in message
        for message in recommendations
    )


def test_invalid_crossing_recommendation():
    with pytest.raises(ValueError):
        generate_recommendation(999)
