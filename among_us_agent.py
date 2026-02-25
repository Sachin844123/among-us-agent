"""
Agentic Among Us Bot

An autonomous AI agent that plays Among Us in a real-time text-based simulation.
The agent parses chat logs, maintains belief states, detects contradictions,
performs tasks, generates deception, votes strategically, and remains stable
under tournament conditions.

This implementation uses rule-based reasoning and structured state management
to provide predictable, debuggable behavior suitable for tournament play.

Architecture:
    Chat Log Input → Chat Parser → GameState Manager → Memory System →
    Contradiction Engine → Suspicion Model → Decision Engine → Text Generator →
    Response Output

All components are wrapped by the Stability Layer for crash-free operation.

Author: Agentic Among Us Bot Team
License: MIT
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any, Set
from collections import defaultdict
import uuid


# ============================================================================
# Core Data Models
# ============================================================================


@dataclass
class GameEvent:
    """
    Represents a game event extracted from chat logs.
    
    Attributes:
        event_type: Type of event (death, vote, task, meeting, round_start)
        timestamp: When the event occurred (integer timestamp)
        involved_players: List of players involved in the event
        location: Optional location where event occurred
        details: Additional event-specific information
    """
    event_type: str
    timestamp: int
    involved_players: List[str]
    location: Optional[str] = None
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Claim:
    """
    Represents a structured player statement with metadata.
    
    Attributes:
        claim_id: Unique identifier for this claim
        player: Player who made the claim
        claim_type: Type of claim (location, witness, task, accusation, vote)
        location: Optional location mentioned in claim
        timestamp: When the claim was made
        witnesses: List of players who can corroborate this claim
        content: Raw text content of the claim
        metadata: Additional claim-specific information
    """
    claim_id: str
    player: str
    claim_type: str
    location: Optional[str]
    timestamp: int
    witnesses: List[str]
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Contradiction:
    """
    Represents a logical inconsistency between claims.
    
    Attributes:
        contradiction_type: Type of contradiction (location_conflict,
                          timeline_impossible, self_contradiction, witness_conflict)
        involved_players: List of players involved in the contradiction
        claim_ids: List of claim IDs that form the contradiction
        description: Human-readable description of the contradiction
        severity: Severity score from 0.0 to 1.0
    """
    contradiction_type: str
    involved_players: List[str]
    claim_ids: List[str]
    description: str
    severity: float = 0.5


@dataclass
class Action:
    """
    Represents an action decision made by the agent.
    
    Attributes:
        action_type: Type of action (task, accusation, vote, statement, skip)
        target: Optional target player for the action
        location: Optional location for the action
        content: Text content describing the action
        metadata: Additional action-specific information
    """
    action_type: str
    target: Optional[str] = None
    location: Optional[str] = None
    content: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class VoteRound:
    """
    Represents a voting round with results.
    
    Attributes:
        round_number: The round number for this vote
        votes: Dictionary mapping voter to target
        eliminated: Player who was eliminated (if any)
        was_impostor: Whether the eliminated player was an impostor
    """
    round_number: int
    votes: Dict[str, str]
    eliminated: Optional[str] = None
    was_impostor: bool = False


@dataclass
class LocationEvent:
    """
    Represents a player location report in the timeline.
    
    Attributes:
        player: Player at this location
        location: The location name
        timestamp: When the player was at this location
        source: Source of information (self_report, witness, task)
    """
    player: str
    location: str
    timestamp: int
    source: str


# ============================================================================
# Utility Functions
# ============================================================================


def generate_claim_id() -> str:
    """Generate a unique claim ID."""
    return str(uuid.uuid4())[:8]


# ============================================================================
# Chat Parser Component
# ============================================================================


class ChatParser:
    """
    Parses chat logs to extract structured game events and player claims.
    
    Handles both structured and semi-structured input formats with graceful
    error handling for malformed input.
    """
    
    def __init__(self):
        """Initialize the chat parser with pattern matchers."""
        pass
    
    def parse_log(self, log_text: str) -> List[GameEvent]:
        """
        Parse raw chat log into structured game events.
        
        Args:
            log_text: Raw chat log text
            
        Returns:
            List of GameEvent instances
        """
        # Placeholder implementation
        return []
    
    def extract_claims(self, log_text: str) -> List[Claim]:
        """
        Extract player claims from chat log.
        
        Args:
            log_text: Raw chat log text
            
        Returns:
            List of Claim instances
        """
        # Placeholder implementation
        return []
    
    def identify_statement_type(self, statement: str) -> str:
        """
        Classify statement type.
        
        Args:
            statement: Player statement text
            
        Returns:
            Statement type: location, witness, task, accusation, or vote
        """
        # Placeholder implementation
        return "statement"


# ============================================================================
# GameState Manager Component
# ============================================================================


class GameStateManager:
    """
    Maintains current game state including players, votes, tasks, and timeline.
    
    Tracks alive/dead players, voting history, task completion, and location
    timeline for contradiction detection and decision making.
    """
    
    def __init__(self):
        """Initialize game state with empty collections."""
        self.alive_players: Set[str] = set()
        self.dead_players: Set[str] = set()
        self.voting_history: List[VoteRound] = []
        self.task_completion: Dict[str, List[str]] = {}
        self.round_number: int = 0
        self.agent_role: Optional[str] = None  # "crewmate" or "impostor"
        self.location_timeline: List[LocationEvent] = []
    
    def update_from_events(self, events: List[GameEvent]) -> None:
        """
        Update state based on parsed game events.
        
        Args:
            events: List of game events to process
        """
        # Placeholder implementation
        pass
    
    def mark_player_dead(self, player: str) -> None:
        """
        Move player from alive to dead.
        
        Args:
            player: Player name
        """
        if player in self.alive_players:
            self.alive_players.remove(player)
            self.dead_players.add(player)
    
    def record_vote(self, voter: str, target: str, round_num: int) -> None:
        """
        Record a vote in voting history.
        
        Args:
            voter: Player who voted
            target: Player who was voted for
            round_num: Round number
        """
        # Placeholder implementation
        pass
    
    def record_task(self, player: str, task: str, location: str) -> None:
        """
        Record task completion.
        
        Args:
            player: Player who completed task
            task: Task name
            location: Location where task was completed
        """
        if player not in self.task_completion:
            self.task_completion[player] = []
        self.task_completion[player].append(f"{task}@{location}")
    
    def add_location_event(self, player: str, location: str, timestamp: int, source: str = "self_report") -> None:
        """
        Add location report to timeline.
        
        Args:
            player: Player at location
            location: Location name
            timestamp: When player was at location
            source: Source of information
        """
        self.location_timeline.append(LocationEvent(player, location, timestamp, source))
    
    def get_alive_players(self) -> Set[str]:
        """Return set of alive players."""
        return self.alive_players.copy()


# ============================================================================
# Memory System Component
# ============================================================================


class MemorySystem:
    """
    Stores per-player claim history as structured data.
    
    Maintains both per-player timelines and global claim list for efficient
    querying. Implements retention policies to prevent unbounded growth.
    """
    
    def __init__(self):
        """Initialize memory system with empty collections."""
        self.player_claims: Dict[str, List[Claim]] = defaultdict(list)
        self.all_claims: List[Claim] = []
        self.max_claims_per_player: int = 100
    
    def store_claim(self, claim: Claim) -> None:
        """
        Store claim in per-player timeline and global list.
        
        Args:
            claim: Claim to store
        """
        self.player_claims[claim.player].append(claim)
        self.all_claims.append(claim)
        
        # Prune if needed
        if len(self.player_claims[claim.player]) > self.max_claims_per_player:
            self.prune_old_claims()
    
    def get_player_claims(self, player: str) -> List[Claim]:
        """
        Return all claims for a specific player in chronological order.
        
        Args:
            player: Player name
            
        Returns:
            List of claims sorted by timestamp
        """
        claims = self.player_claims.get(player, [])
        return sorted(claims, key=lambda c: c.timestamp)
    
    def get_claims_by_type(self, claim_type: str) -> List[Claim]:
        """
        Return all claims of a specific type.
        
        Args:
            claim_type: Type of claim to retrieve
            
        Returns:
            List of claims matching type
        """
        return [c for c in self.all_claims if c.claim_type == claim_type]
    
    def get_claims_in_timerange(self, start: int, end: int) -> List[Claim]:
        """
        Return claims within timestamp range.
        
        Args:
            start: Start timestamp
            end: End timestamp
            
        Returns:
            List of claims in range
        """
        return [c for c in self.all_claims if start <= c.timestamp <= end]
    
    def prune_old_claims(self) -> None:
        """Remove oldest claims if memory exceeds limits."""
        for player in self.player_claims:
            if len(self.player_claims[player]) > self.max_claims_per_player:
                # Keep most recent claims
                self.player_claims[player] = sorted(
                    self.player_claims[player],
                    key=lambda c: c.timestamp
                )[-self.max_claims_per_player:]


# ============================================================================
# Contradiction Engine Component
# ============================================================================


class ContradictionEngine:
    """
    Detects logical inconsistencies between claims.
    
    Implements multiple contradiction detection algorithms for location
    conflicts, timeline impossibilities, self-contradictions, and witness
    conflicts.
    """
    
    def __init__(self, memory: MemorySystem, gamestate: GameStateManager):
        """
        Initialize contradiction engine.
        
        Args:
            memory: Memory system instance
            gamestate: GameState manager instance
        """
        self.memory = memory
        self.gamestate = gamestate
    
    def detect_all_contradictions(self) -> List[Contradiction]:
        """
        Run all contradiction detection algorithms.
        
        Returns:
            List of detected contradictions
        """
        contradictions = []
        contradictions.extend(self.detect_location_conflicts())
        contradictions.extend(self.detect_timeline_impossibilities())
        contradictions.extend(self.detect_self_contradictions())
        contradictions.extend(self.detect_witness_conflicts())
        return contradictions
    
    def detect_location_conflicts(self) -> List[Contradiction]:
        """
        Find cases where two players claim different locations at same time.
        
        Returns:
            List of location conflict contradictions
        """
        # Placeholder implementation
        return []
    
    def detect_timeline_impossibilities(self) -> List[Contradiction]:
        """
        Find impossible movement sequences.
        
        Returns:
            List of timeline impossibility contradictions
        """
        # Placeholder implementation
        return []
    
    def detect_self_contradictions(self) -> List[Contradiction]:
        """
        Find cases where a player contradicts their own previous statement.
        
        Returns:
            List of self-contradiction contradictions
        """
        # Placeholder implementation
        return []
    
    def detect_witness_conflicts(self) -> List[Contradiction]:
        """
        Find mutually exclusive witness claims.
        
        Returns:
            List of witness conflict contradictions
        """
        # Placeholder implementation
        return []


# ============================================================================
# Suspicion Model Component
# ============================================================================


class SuspicionModel:
    """
    Calculates and maintains suspicion scores for all players.
    
    Uses weighted scoring based on contradictions, vote alignment, survival
    patterns, and task timing to identify likely impostors.
    """
    
    def __init__(self, gamestate: GameStateManager):
        """
        Initialize suspicion model.
        
        Args:
            gamestate: GameState manager instance
        """
        self.gamestate = gamestate
        self.suspicion_scores: Dict[str, float] = defaultdict(float)
        self.base_score: float = 0.0
        self.max_score: float = 100.0
    
    def update_from_contradictions(self, contradictions: List[Contradiction]) -> None:
        """
        Increase suspicion for players involved in contradictions.
        
        Args:
            contradictions: List of detected contradictions
        """
        for contradiction in contradictions:
            for player in contradiction.involved_players:
                self.suspicion_scores[player] += 15.0 * contradiction.severity
    
    def update_from_votes(self) -> None:
        """Adjust suspicion based on vote alignment with impostor outcomes."""
        # Placeholder implementation
        pass
    
    def update_from_survival(self) -> None:
        """Adjust suspicion based on survival patterns."""
        # Placeholder implementation
        pass
    
    def update_from_tasks(self) -> None:
        """Adjust suspicion based on task completion timing."""
        # Placeholder implementation
        pass
    
    def get_suspicion_score(self, player: str) -> float:
        """
        Return normalized suspicion score for player.
        
        Args:
            player: Player name
            
        Returns:
            Suspicion score in range [0, max_score]
        """
        return min(self.suspicion_scores.get(player, 0.0), self.max_score)
    
    def get_most_suspicious(self, n: int = 1) -> List[str]:
        """
        Return n most suspicious players.
        
        Args:
            n: Number of players to return
            
        Returns:
            List of player names sorted by suspicion (highest first)
        """
        sorted_players = sorted(
            self.suspicion_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )
        return [player for player, score in sorted_players[:n]]
    
    def normalize_scores(self) -> None:
        """Normalize all scores to [0, max_score] range."""
        if not self.suspicion_scores:
            return
        
        max_current = max(self.suspicion_scores.values())
        if max_current > self.max_score:
            scale = self.max_score / max_current
            for player in self.suspicion_scores:
                self.suspicion_scores[player] *= scale


# ============================================================================
# Decision Engine Component
# ============================================================================


class DecisionEngine:
    """
    Makes role-specific strategic decisions for tasks, accusations, and votes.
    
    Implements separate logic for Crewmate and Impostor roles with consistency
    tracking to avoid self-contradictions.
    """
    
    def __init__(self, gamestate: GameStateManager, suspicion: SuspicionModel, memory: MemorySystem):
        """
        Initialize decision engine.
        
        Args:
            gamestate: GameState manager instance
            suspicion: Suspicion model instance
            memory: Memory system instance
        """
        self.gamestate = gamestate
        self.suspicion = suspicion
        self.memory = memory
        self.agent_statements: List[str] = []
    
    def decide_action(self) -> Action:
        """
        Decide what action to take this turn.
        
        Returns:
            Action to perform
        """
        if self.gamestate.agent_role == "crewmate":
            return self._decide_crewmate_action()
        elif self.gamestate.agent_role == "impostor":
            return self._decide_impostor_action()
        else:
            return Action("skip", content="Observing for now.")
    
    def _decide_crewmate_action(self) -> Action:
        """Decide action as Crewmate."""
        # Placeholder implementation
        return Action("skip", content="Observing as crewmate.")
    
    def _decide_impostor_action(self) -> Action:
        """Decide action as Impostor."""
        # Placeholder implementation
        return Action("skip", content="Observing as impostor.")


# ============================================================================
# Text Generator Component
# ============================================================================


class TextGenerator:
    """
    Produces natural language responses that are safe, consistent, and believable.
    
    Uses template-based generation with content safety filtering to ensure
    tournament compliance.
    """
    
    def __init__(self, decision_engine: Optional[DecisionEngine] = None):
        """
        Initialize text generator.
        
        Args:
            decision_engine: Decision engine instance for consistency checking
        """
        self.decision_engine = decision_engine
        self.templates = self._load_templates()
        self.forbidden_words = self._load_forbidden_words()
    
    def generate_response(self, action: Action) -> str:
        """
        Generate natural language response for action.
        
        Args:
            action: Action to generate response for
            
        Returns:
            Natural language response
        """
        # Placeholder implementation
        return action.content
    
    def _load_templates(self) -> Dict[str, List[str]]:
        """Load response templates."""
        return {
            "location": ["I was in {location}.", "I was at {location}."],
            "task": ["I completed {task} in {location}.", "Done with {task} at {location}."],
            "accusation": ["I think {target} is suspicious.", "{target} seems suspicious."],
            "vote": ["I vote for {target}.", "Voting {target}."],
            "skip": ["I'll skip this round.", "Skipping."]
        }
    
    def _load_forbidden_words(self) -> Set[str]:
        """Load list of forbidden words."""
        return set()  # Placeholder


# ============================================================================
# Stability Layer Component
# ============================================================================


class StabilityLayer:
    """
    Ensures crash-free operation under all conditions.
    
    Provides exception handling, bounds checking, and fallback behaviors
    for all components.
    """
    
    @staticmethod
    def safe_parse(parser: ChatParser, log_text: str) -> List[GameEvent]:
        """Parse with fallback to empty list."""
        try:
            return parser.parse_log(log_text)
        except Exception:
            return []
    
    @staticmethod
    def safe_decide(decision_engine: DecisionEngine) -> Action:
        """Decide with fallback to skip action."""
        try:
            return decision_engine.decide_action()
        except Exception:
            return Action("skip", content="Observing for now.")
    
    @staticmethod
    def safe_generate(text_gen: TextGenerator, action: Action) -> str:
        """Generate with fallback to default message."""
        try:
            return text_gen.generate_response(action)
        except Exception:
            return "I'm observing for now."


# ============================================================================
# Main Agent Class
# ============================================================================


class AmongUsAgent:
    """
    Main agent class that integrates all components.
    
    Provides the tournament interface for processing turns and generating
    responses.
    """
    
    def __init__(self):
        """Initialize agent with all components."""
        self.parser = ChatParser()
        self.gamestate = GameStateManager()
        self.memory = MemorySystem()
        self.contradiction_engine = ContradictionEngine(self.memory, self.gamestate)
        self.suspicion = SuspicionModel(self.gamestate)
        self.decision_engine = DecisionEngine(self.gamestate, self.suspicion, self.memory)
        self.text_generator = TextGenerator(self.decision_engine)
        self.stability = StabilityLayer()
    
    def process_turn(self, chat_log: str) -> str:
        """
        Process a turn and generate response.
        
        Args:
            chat_log: Raw chat log text
            
        Returns:
            Natural language response
        """
        # Parse input
        events = self.stability.safe_parse(self.parser, chat_log)
        
        # Update state
        self.gamestate.update_from_events(events)
        
        # Extract and store claims
        claims = self.parser.extract_claims(chat_log)
        for claim in claims:
            self.memory.store_claim(claim)
        
        # Detect contradictions
        contradictions = self.contradiction_engine.detect_all_contradictions()
        
        # Update suspicion
        self.suspicion.update_from_contradictions(contradictions)
        
        # Decide action
        action = self.stability.safe_decide(self.decision_engine)
        
        # Generate response
        response = self.stability.safe_generate(self.text_generator, action)
        
        return response


# ============================================================================
# Entry Point
# ============================================================================


if __name__ == "__main__":
    agent = AmongUsAgent()
    print("Agentic Among Us Bot initialized.")
    print("Ready for tournament play.")
