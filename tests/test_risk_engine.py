from src.event_processor import process_event
from src.database import resolve_event
from src.risk_engine import (
    calculate_safety_score,
    classify_risk,
    detect_recurring_failures
)


def test_initial_score():
    assert calculate_safety_score(1) == 100


def test_signal_malfunction():
    process_event(1, "SIG-001", "Signal malfunction")

    assert calculate_safety_score(1) == 90


def test_communication_failure():
    process_event(1, "SIG-002", "Communication failure")

    assert calculate_safety_score(1) == 85


def test_gate_malfunction():
    process_event(1, "GATE-001", "Gate malfunction")

    assert calculate_safety_score(1) == 80


def test_collision():
    process_event(1, "TEST-001", "Collision reported")

    assert calculate_safety_score(1) == 70


def test_recurring_failures():
    process_event(1, "SIG-001", "Signal malfunction")
    process_event(1, "SIG-001", "Signal malfunction")

    assert detect_recurring_failures(1) == {"SIG-001": 2}
    assert calculate_safety_score(1) == 80


def test_high_risk():
    assert classify_risk(60) == "High risk"


def test_risk_boundaries():
    assert classify_risk(90) == "Low recorded risk"
    assert classify_risk(89) == "Needs attention"
    assert classify_risk(70) == "Needs attention"
    assert classify_risk(69) == "High risk"


def test_minimum_score():
    for i in range(6):
        process_event(1, f"GATE-{i}", "Gate malfunction")

    assert calculate_safety_score(1) == 0


def test_score_recovery():
    event_id = process_event(
        1, "SIG-001", "Signal malfunction"
    )

    assert calculate_safety_score(1) == 90

    resolve_event(event_id)

    assert calculate_safety_score(1) == 100


def test_independent_crossings():
    process_event(1, "SIG-001", "Signal malfunction")

    assert calculate_safety_score(1) == 90
    assert calculate_safety_score(2) == 100


def test_resolved_failure_history():
    first = process_event(
        1, "SIG-001", "Signal malfunction"
    )

    second = process_event(
        1, "SIG-001", "Signal malfunction"
    )

    resolve_event(first)
    resolve_event(second)

    assert calculate_safety_score(1) == 100
    assert detect_recurring_failures(1) == {"SIG-001": 2} 
