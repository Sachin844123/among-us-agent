"""
Test suite for Agentic Among Us Bot

This test suite includes both unit tests and property-based tests using Hypothesis.
Property-based tests validate universal correctness properties across many inputs,
while unit tests validate specific examples and edge cases.

Test Organization:
    - Data model tests
    - Chat parser tests
    - GameState manager tests
    - Memory system tests
    - Contradiction engine tests
    - Suspicion model tests
    - Decision engine tests
    - Text generator tests
    - Stability layer tests
    - Integration tests

Each property test is tagged with: # Feature: agentic-among-us-bot, Property N
"""

import pytest
from hypothesis import given, settings, strategies as st, assume
from among_us_agent import (
    GameEvent, Claim, Contradiction, Action, VoteRound, LocationEvent,
    generate_claim_id
)


# ============================================================================
# Hypothesis Strategies for Data Models
# ============================================================================


@st.composite
def st_game_event(draw):
    """Strategy for generating GameEvent instances."""
    event_type = draw(st.sampled_from([
        "death", "vote", "task", "meeting", "round_start"
    ]))
    timestamp = draw(st.integers(min_value=0, max_value=10000))
    num_players = draw(st.integers(min_value=0, max_value=5))
    involved_players = draw(st.lists(
        st.text(min_size=1, max_size=10, alphabet=st.characters(
            whitelist_categories=('Lu', 'Ll')
        )),
        min_size=num_players,
        max_size=num_players,
        unique=True
    ))
    location = draw(st.one_of(
        st.none(),
        st.sampled_from([
            "Cafeteria", "Medbay", "Electrical", "Storage", "Admin",
            "Navigation", "Weapons", "Shields", "Communications", "Reactor"
        ])
    ))
    details = draw(st.dictionaries(
        st.text(min_size=1, max_size=10),
        st.one_of(st.text(), st.integers(), st.booleans())
    ))
    return GameEvent(event_type, timestamp, involved_players, location, details)


@st.composite
def st_claim(draw):
    """Strategy for generating Claim instances."""
    claim_id = generate_claim_id()
    player = draw(st.text(min_size=1, max_size=10, alphabet=st.characters(
        whitelist_categories=('Lu', 'Ll')
    )))
    claim_type = draw(st.sampled_from([
        "location", "witness", "task", "accusation", "vote"
    ]))
    location = draw(st.one_of(
        st.none(),
        st.sampled_from([
            "Cafeteria", "Medbay", "Electrical", "Storage", "Admin",
            "Navigation", "Weapons", "Shields", "Communications", "Reactor"
        ])
    ))
    timestamp = draw(st.integers(min_value=0, max_value=10000))
    witnesses = draw(st.lists(
        st.text(min_size=1, max_size=10, alphabet=st.characters(
            whitelist_categories=('Lu', 'Ll')
        )),
        max_size=3,
        unique=True
    ))
    content = draw(st.text(min_size=0, max_size=100))
    metadata = draw(st.dictionaries(
        st.text(min_size=1, max_size=10),
        st.one_of(st.text(), st.integers(), st.booleans()),
        max_size=3
    ))
    return Claim(claim_id, player, claim_type, location, timestamp, witnesses, content, metadata)


@st.composite
def st_contradiction(draw):
    """Strategy for generating Contradiction instances."""
    contradiction_type = draw(st.sampled_from([
        "location_conflict", "timeline_impossible", "self_contradiction", "witness_conflict"
    ]))
    num_players = draw(st.integers(min_value=2, max_value=5))
    involved_players = draw(st.lists(
        st.text(min_size=1, max_size=10, alphabet=st.characters(
            whitelist_categories=('Lu', 'Ll')
        )),
        min_size=num_players,
        max_size=num_players,
        unique=True
    ))
    num_claims = draw(st.integers(min_value=2, max_value=5))
    claim_ids = draw(st.lists(
        st.text(min_size=8, max_size=8),
        min_size=num_claims,
        max_size=num_claims,
        unique=True
    ))
    description = draw(st.text(min_size=10, max_size=100))
    severity = draw(st.floats(min_value=0.0, max_value=1.0))
    return Contradiction(contradiction_type, involved_players, claim_ids, description, severity)


@st.composite
def st_action(draw):
    """Strategy for generating Action instances."""
    action_type = draw(st.sampled_from([
        "task", "accusation", "vote", "statement", "skip"
    ]))
    target = draw(st.one_of(
        st.none(),
        st.text(min_size=1, max_size=10, alphabet=st.characters(
            whitelist_categories=('Lu', 'Ll')
        ))
    ))
    location = draw(st.one_of(
        st.none(),
        st.sampled_from([
            "Cafeteria", "Medbay", "Electrical", "Storage", "Admin",
            "Navigation", "Weapons", "Shields", "Communications", "Reactor"
        ])
    ))
    content = draw(st.text(min_size=0, max_size=100))
    metadata = draw(st.dictionaries(
        st.text(min_size=1, max_size=10),
        st.one_of(st.text(), st.integers(), st.booleans()),
        max_size=3
    ))
    return Action(action_type, target, location, content, metadata)


# ============================================================================
# Unit Tests for Data Models
# ============================================================================


def test_game_event_creation():
    """Test GameEvent instantiation with valid values."""
    event = GameEvent("death", 100, ["Alice"], "Cafeteria", {"killer": "Bob"})
    assert event.event_type == "death"
    assert event.timestamp == 100
    assert event.involved_players == ["Alice"]
    assert event.location == "Cafeteria"
    assert event.details["killer"] == "Bob"


def test_claim_creation():
    """Test Claim instantiation with valid values."""
    claim_id = generate_claim_id()
    claim = Claim(claim_id, "Alice", "location", "Medbay", 100, ["Bob"], "I was in Medbay", {})
    assert claim.claim_id == claim_id
    assert claim.player == "Alice"
    assert claim.claim_type == "location"
    assert claim.location == "Medbay"
    assert claim.timestamp == 100
    assert claim.witnesses == ["Bob"]
    assert claim.content == "I was in Medbay"


def test_contradiction_creation():
    """Test Contradiction instantiation with valid values."""
    contradiction = Contradiction(
        "location_conflict",
        ["Alice", "Bob"],
        ["claim1", "claim2"],
        "Alice and Bob claim different locations",
        0.8
    )
    assert contradiction.contradiction_type == "location_conflict"
    assert contradiction.involved_players == ["Alice", "Bob"]
    assert contradiction.claim_ids == ["claim1", "claim2"]
    assert contradiction.severity == 0.8


def test_action_creation():
    """Test Action instantiation with valid values."""
    action = Action("vote", "Bob", None, "I vote for Bob", {})
    assert action.action_type == "vote"
    assert action.target == "Bob"
    assert action.content == "I vote for Bob"


def test_vote_round_creation():
    """Test VoteRound instantiation with valid values."""
    vote_round = VoteRound(1, {"Alice": "Bob", "Charlie": "Bob"}, "Bob", False)
    assert vote_round.round_number == 1
    assert vote_round.votes == {"Alice": "Bob", "Charlie": "Bob"}
    assert vote_round.eliminated == "Bob"
    assert vote_round.was_impostor is False


def test_location_event_creation():
    """Test LocationEvent instantiation with valid values."""
    loc_event = LocationEvent("Alice", "Cafeteria", 100, "self_report")
    assert loc_event.player == "Alice"
    assert loc_event.location == "Cafeteria"
    assert loc_event.timestamp == 100
    assert loc_event.source == "self_report"


# ============================================================================
# Property-Based Tests for Data Models
# ============================================================================


@given(st_game_event())
@settings(max_examples=100)
def test_property_game_event_structure(event):
    """Property: All GameEvent instances have required fields."""
    assert isinstance(event.event_type, str)
    assert isinstance(event.timestamp, int)
    assert isinstance(event.involved_players, list)
    assert event.location is None or isinstance(event.location, str)
    assert isinstance(event.details, dict)


@given(st_claim())
@settings(max_examples=100)
def test_property_claim_structure(claim):
    """Property: All Claim instances have required fields."""
    assert isinstance(claim.claim_id, str)
    assert isinstance(claim.player, str)
    assert isinstance(claim.claim_type, str)
    assert claim.location is None or isinstance(claim.location, str)
    assert isinstance(claim.timestamp, int)
    assert isinstance(claim.witnesses, list)
    assert isinstance(claim.content, str)
    assert isinstance(claim.metadata, dict)


@given(st_contradiction())
@settings(max_examples=100)
def test_property_contradiction_structure(contradiction):
    """Property: All Contradiction instances have required fields."""
    assert isinstance(contradiction.contradiction_type, str)
    assert isinstance(contradiction.involved_players, list)
    assert len(contradiction.involved_players) >= 2
    assert isinstance(contradiction.claim_ids, list)
    assert len(contradiction.claim_ids) >= 2
    assert isinstance(contradiction.description, str)
    assert isinstance(contradiction.severity, float)
    assert 0.0 <= contradiction.severity <= 1.0


@given(st_action())
@settings(max_examples=100)
def test_property_action_structure(action):
    """Property: All Action instances have required fields."""
    assert isinstance(action.action_type, str)
    assert action.target is None or isinstance(action.target, str)
    assert action.location is None or isinstance(action.location, str)
    assert isinstance(action.content, str)
    assert isinstance(action.metadata, dict)


# ============================================================================
# Placeholder Tests for Future Components
# ============================================================================


def test_placeholder_chat_parser():
    """Placeholder for ChatParser tests."""
    # Will be implemented when ChatParser is added
    pass


def test_placeholder_gamestate_manager():
    """Placeholder for GameStateManager tests."""
    # Will be implemented when GameStateManager is added
    pass


def test_placeholder_memory_system():
    """Placeholder for MemorySystem tests."""
    # Will be implemented when MemorySystem is added
    pass


def test_placeholder_contradiction_engine():
    """Placeholder for ContradictionEngine tests."""
    # Will be implemented when ContradictionEngine is added
    pass


def test_placeholder_suspicion_model():
    """Placeholder for SuspicionModel tests."""
    # Will be implemented when SuspicionModel is added
    pass


def test_placeholder_decision_engine():
    """Placeholder for DecisionEngine tests."""
    # Will be implemented when DecisionEngine is added
    pass


def test_placeholder_text_generator():
    """Placeholder for TextGenerator tests."""
    # Will be implemented when TextGenerator is added
    pass


def test_placeholder_stability_layer():
    """Placeholder for StabilityLayer tests."""
    # Will be implemented when StabilityLayer is added
    pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
