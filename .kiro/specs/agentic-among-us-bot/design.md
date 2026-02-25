# Design Document: Agentic Among Us Bot

## Overview

The Agentic Among Us Bot is a single-file Python agent that plays Among Us in a real-time text-based simulation. The system uses rule-based reasoning and structured state management to parse chat logs, detect contradictions, maintain suspicion models, and make strategic decisions as either a Crewmate or Impostor.

The architecture prioritizes tournament stability, logical consistency, and content safety over complex machine learning approaches. The design uses modular classes within a single file, with clear separation between perception (parsing), cognition (reasoning), and action (decision-making and text generation).

### Design Philosophy

1. **Rule-based over RL**: Reinforcement learning is risky in live tournaments due to unpredictable behavior under novel conditions. Rule-based systems provide predictable, debuggable behavior.

2. **Structured reasoning**: All claims are stored as structured data with explicit fields (player, location, timestamp, witnesses) to enable precise contradiction detection.

3. **Defensive programming**: Every component includes exception handling, bounds checking, and fallback behaviors to prevent crashes.

4. **Modular single-file**: Components are organized as classes with clear interfaces, making the codebase maintainable despite being in one file.

## Architecture

The system consists of seven primary components organized in a processing pipeline:

```
Chat Log Input
      ↓
[Chat Parser] → Extracts structured claims
      ↓
[GameState Manager] → Updates game state
      ↓
[Memory System] → Stores claims per player
      ↓
[Contradiction Engine] → Detects logical conflicts
      ↓
[Suspicion Model] → Calculates suspicion scores
      ↓
[Decision Engine] → Makes role-specific decisions
      ↓
[Text Generator] → Produces natural language output
      ↓
Response Output
```

All components are wrapped by the **Stability Layer**, which provides exception handling, bounds checking, and fallback behaviors.

### Component Interaction Flow

1. **Input Phase**: Chat Parser receives raw text and extracts structured game events and claims
2. **State Update Phase**: GameState Manager updates alive/dead players, votes, tasks, and timeline
3. **Memory Phase**: Memory System stores new claims in per-player timelines
4. **Analysis Phase**: Contradiction Engine scans for logical conflicts across claims
5. **Scoring Phase**: Suspicion Model updates scores based on contradictions and patterns
6. **Decision Phase**: Decision Engine selects actions based on role and current state
7. **Output Phase**: Text Generator produces natural language response

## Components and Interfaces

### 1. Chat Parser

**Purpose**: Extract structured information from raw chat logs.

**Interface**:
```python
class ChatParser:
    def parse_log(self, log_text: str) -> List[GameEvent]:
        """Parse raw chat log into structured game events."""
        pass
    
    def extract_claims(self, log_text: str) -> List[Claim]:
        """Extract player claims from chat log."""
        pass
    
    def identify_statement_type(self, statement: str) -> StatementType:
        """Classify statement as location, witness, task, accusation, or vote."""
        pass
```

**Implementation Strategy**:
- Use regex patterns for structured logs
- Use keyword matching for semi-structured logs
- Extract player names, locations, timestamps, and actions
- Handle malformed input with try-except and default values
- Return empty lists rather than None to prevent null reference errors

**Statement Types**:
- `LOCATION`: "I was in Cafeteria"
- `WITNESS`: "I saw Alice in Medbay"
- `TASK`: "I completed wiring in Electrical"
- `ACCUSATION`: "Bob is suspicious"
- `VOTE`: "I vote for Charlie"

### 2. GameState Manager

**Purpose**: Maintain current game state including players, votes, tasks, and timeline.

**Interface**:
```python
class GameStateManager:
    def __init__(self):
        self.alive_players: Set[str] = set()
        self.dead_players: Set[str] = set()
        self.voting_history: List[VoteRound] = []
        self.task_completion: Dict[str, List[str]] = {}
        self.round_number: int = 0
        self.agent_role: str = None  # "crewmate" or "impostor"
        self.location_timeline: List[LocationEvent] = []
    
    def update_from_events(self, events: List[GameEvent]) -> None:
        """Update state based on parsed game events."""
        pass
    
    def mark_player_dead(self, player: str) -> None:
        """Move player from alive to dead."""
        pass
    
    def record_vote(self, voter: str, target: str, round_num: int) -> None:
        """Record a vote in voting history."""
        pass
    
    def record_task(self, player: str, task: str, location: str) -> None:
        """Record task completion."""
        pass
    
    def add_location_event(self, player: str, location: str, timestamp: int) -> None:
        """Add location report to timeline."""
        pass
    
    def get_alive_players(self) -> Set[str]:
        """Return set of alive players."""
        pass
```

**Implementation Strategy**:
- Use sets for O(1) player lookups
- Use lists for chronological histories
- Validate all inputs before updating state
- Provide query methods for decision engine

### 3. Memory System

**Purpose**: Store per-player claim history as structured data.

**Interface**:
```python
class Claim:
    def __init__(self, player: str, claim_type: str, location: str, 
                 timestamp: int, witnesses: List[str], content: str):
        self.player = player
        self.claim_type = claim_type
        self.location = location
        self.timestamp = timestamp
        self.witnesses = witnesses
        self.content = content
        self.claim_id = generate_id()

class MemorySystem:
    def __init__(self):
        self.player_claims: Dict[str, List[Claim]] = defaultdict(list)
        self.all_claims: List[Claim] = []
        self.max_claims_per_player: int = 100  # Prevent unbounded growth
    
    def store_claim(self, claim: Claim) -> None:
        """Store claim in per-player timeline and global list."""
        pass
    
    def get_player_claims(self, player: str) -> List[Claim]:
        """Return all claims for a specific player in chronological order."""
        pass
    
    def get_claims_by_type(self, claim_type: str) -> List[Claim]:
        """Return all claims of a specific type."""
        pass
    
    def get_claims_in_timerange(self, start: int, end: int) -> List[Claim]:
        """Return claims within timestamp range."""
        pass
    
    def prune_old_claims(self) -> None:
        """Remove oldest claims if memory exceeds limits."""
        pass
```

**Implementation Strategy**:
- Store claims in both per-player dict and global list for different query patterns
- Implement retention policy: keep most recent N claims per player
- Use claim IDs for reference in contradiction reports
- Sort claims by timestamp for timeline queries

### 4. Contradiction Engine

**Purpose**: Detect logical inconsistencies between claims.

**Interface**:
```python
class Contradiction:
    def __init__(self, contradiction_type: str, involved_players: List[str],
                 claim_ids: List[str], description: str):
        self.contradiction_type = contradiction_type
        self.involved_players = involved_players
        self.claim_ids = claim_ids
        self.description = description

class ContradictionEngine:
    def __init__(self, memory: MemorySystem, gamestate: GameStateManager):
        self.memory = memory
        self.gamestate = gamestate
    
    def detect_all_contradictions(self) -> List[Contradiction]:
        """Run all contradiction detection algorithms."""
        pass
    
    def detect_location_conflicts(self) -> List[Contradiction]:
        """Find cases where two players claim different locations at same time."""
        pass
    
    def detect_timeline_impossibilities(self) -> List[Contradiction]:
        """Find impossible movement sequences (e.g., Cafeteria → Reactor in 1 second)."""
        pass
    
    def detect_self_contradictions(self) -> List[Contradiction]:
        """Find cases where a player contradicts their own previous statement."""
        pass
    
    def detect_witness_conflicts(self) -> List[Contradiction]:
        """Find mutually exclusive witness claims."""
        pass
```

**Implementation Strategy**:
- **Location conflicts**: For each timestamp, check if multiple players claim to be in different locations
- **Timeline impossibilities**: Check if player movement between locations is physically possible given time constraints
- **Self-contradictions**: Compare each player's claims against their own history
- **Witness conflicts**: If Alice says "I saw Bob in X" and Bob says "I was in Y", flag conflict
- Use O(n²) algorithms with early termination to keep complexity manageable
- Cache contradiction results per round to avoid recomputation

### 5. Suspicion Model

**Purpose**: Calculate and maintain suspicion scores for all players.

**Interface**:
```python
class SuspicionModel:
    def __init__(self, gamestate: GameStateManager):
        self.gamestate = gamestate
        self.suspicion_scores: Dict[str, float] = defaultdict(float)
        self.base_score: float = 0.0
        self.max_score: float = 100.0
    
    def update_from_contradictions(self, contradictions: List[Contradiction]) -> None:
        """Increase suspicion for players involved in contradictions."""
        pass
    
    def update_from_votes(self) -> None:
        """Adjust suspicion based on vote alignment with impostor outcomes."""
        pass
    
    def update_from_survival(self) -> None:
        """Adjust suspicion based on survival patterns."""
        pass
    
    def update_from_tasks(self) -> None:
        """Adjust suspicion based on task completion timing."""
        pass
    
    def get_suspicion_score(self, player: str) -> float:
        """Return normalized suspicion score for player."""
        pass
    
    def get_most_suspicious(self, n: int = 1) -> List[str]:
        """Return n most suspicious players."""
        pass
    
    def normalize_scores(self) -> None:
        """Normalize all scores to [0, max_score] range."""
        pass
```

**Implementation Strategy**:
- **Contradiction penalty**: +15 points per contradiction involvement
- **Vote alignment**: +10 points if player voted to save someone who later killed
- **Survival pattern**: +5 points if player survives while others die nearby
- **Task timing**: +8 points if task reported at suspicious time (e.g., right after kill)
- Normalize scores after each update to keep them in [0, 100] range
- Use weighted scoring: contradictions > vote alignment > survival > tasks

**Scoring Rationale**:
- Contradictions are strongest signal (direct evidence of lying)
- Vote alignment is medium signal (could be coincidence)
- Survival is weak signal (could be luck)
- Task timing is medium signal (impostors fake tasks)

### 6. Decision Engine

**Purpose**: Make role-specific strategic decisions for tasks, accusations, and votes.

**Interface**:
```python
class DecisionEngine:
    def __init__(self, gamestate: GameStateManager, suspicion: SuspicionModel,
                 memory: MemorySystem):
        self.gamestate = gamestate
        self.suspicion = suspicion
        self.memory = memory
        self.agent_statements: List[str] = []  # Track our own statements for consistency
    
    def decide_action(self) -> Action:
        """Decide what action to take this turn."""
        pass
    
    # Crewmate methods
    def select_task(self) -> str:
        """Select which task to perform."""
        pass
    
    def generate_accusation(self) -> Optional[str]:
        """Generate accusation if sufficient evidence exists."""
        pass
    
    def vote_as_crewmate(self) -> str:
        """Vote for most suspicious player or skip."""
        pass
    
    # Impostor methods
    def generate_alibi(self) -> str:
        """Generate consistent alibi for impostor."""
        pass
    
    def select_kill_target(self) -> str:
        """Select which player to kill."""
        pass
    
    def vote_as_impostor(self) -> str:
        """Vote to frame innocent or protect impostor allies."""
        pass
    
    def fake_task_report(self) -> str:
        """Generate plausible fake task completion."""
        pass
    
    def generate_defense(self, accusation: str) -> str:
        """Generate defensive statement when accused."""
        pass
```

**Implementation Strategy**:

**Crewmate Logic**:
- **Task selection**: Prioritize tasks in high-traffic areas (more witnesses)
- **Accusation threshold**: Only accuse if suspicion score > 70
- **Voting**: Vote for highest suspicion score, skip if all scores < 50
- **Reporting**: Always report task completion truthfully

**Impostor Logic**:
- **Alibi generation**: 
  - Check what locations are plausible given timeline
  - Avoid claiming to be in locations where kills occurred
  - Maintain consistency with previous alibis
- **Kill targeting**:
  - Prioritize players who have accused the agent
  - Prioritize players with low suspicion (they're threats)
  - Avoid killing in front of witnesses
- **Voting**: 
  - Vote for innocent players with medium suspicion (easy to frame)
  - Avoid voting for other impostors if known
- **Fake tasks**:
  - Report tasks in locations the agent actually visited
  - Time reports to match plausible task duration
  - Avoid reporting tasks that were already completed by others

**Consistency Tracking**:
- Store all agent statements in `agent_statements` list
- Before generating new statement, check against previous statements
- Ensure no self-contradictions

### 7. Text Generator

**Purpose**: Produce natural language responses that are safe, consistent, and believable.

**Interface**:
```python
class TextGenerator:
    def __init__(self, decision_engine: DecisionEngine):
        self.decision_engine = decision_engine
        self.templates = self._load_templates()
        self.forbidden_words = self._load_forbidden_words()
    
    def generate_response(self, action: Action) -> str:
        """Generate natural language response for action."""
        pass
    
    def generate_location_statement(self, location: str) -> str:
        """Generate statement about being in a location."""
        pass
    
    def generate_task_statement(self, task: str, location: str) -> str:
        """Generate statement about completing a task."""
        pass
    
    def generate_accusation_statement(self, target: str, reason: str) -> str:
        """Generate accusation with logical reasoning."""
        pass
    
    def generate_vote_statement(self, target: str) -> str:
        """Generate vote statement."""
        pass
    
    def generate_defense_statement(self, accusation: str) -> str:
        """Generate defensive statement."""
        pass
    
    def sanitize_output(self, text: str) -> str:
        """Remove forbidden words and ensure content safety."""
        pass
    
    def _load_templates(self) -> Dict[str, List[str]]:
        """Load response templates."""
        pass
    
    def _load_forbidden_words(self) -> Set[str]:
        """Load list of forbidden words."""
        pass
```

**Implementation Strategy**:
- Use template-based generation with variable substitution
- Templates organized by action type (location, task, accusation, vote, defense)
- Multiple templates per type for variety
- Sanitization pass removes offensive content
- Validation pass ensures no hallucinated facts

**Template Examples**:
```python
LOCATION_TEMPLATES = [
    "I was in {location}.",
    "I was at {location} during that time.",
    "You can find me in {location}.",
]

TASK_TEMPLATES = [
    "I completed {task} in {location}.",
    "Just finished {task} at {location}.",
    "Done with {task} in {location}.",
]

ACCUSATION_TEMPLATES = [
    "I think {target} is suspicious because {reason}.",
    "{target} has been acting strange. {reason}.",
    "We should look at {target}. {reason}.",
]

VOTE_TEMPLATES = [
    "I vote for {target}.",
    "My vote is {target}.",
    "Voting {target}.",
]

DEFENSE_TEMPLATES = [
    "That's not true. {counter_evidence}.",
    "I can explain. {counter_evidence}.",
    "You're wrong about me. {counter_evidence}.",
]
```

**Content Safety**:
- Forbidden words list includes offensive terms, slurs, and violent language
- Accusations focus on logical reasoning, not personal attacks
- No generation of PII or real-world references
- All output passes through sanitization filter

### 8. Stability Layer

**Purpose**: Ensure crash-free operation under all conditions.

**Implementation Strategy**:
- Wrap all component methods in try-except blocks
- Provide fallback behaviors for each component
- Implement bounds checking on all array/dict accesses
- Add iteration limits to prevent infinite loops
- Monitor memory usage and trigger pruning when needed

**Fallback Behaviors**:
```python
class StabilityLayer:
    @staticmethod
    def safe_parse(parser: ChatParser, log_text: str) -> List[GameEvent]:
        """Parse with fallback to empty list."""
        try:
            return parser.parse_log(log_text)
        except Exception as e:
            log_error(f"Parse error: {e}")
            return []
    
    @staticmethod
    def safe_decide(decision_engine: DecisionEngine) -> Action:
        """Decide with fallback to skip action."""
        try:
            return decision_engine.decide_action()
        except Exception as e:
            log_error(f"Decision error: {e}")
            return Action(type="skip", content="I'll skip this round.")
    
    @staticmethod
    def safe_generate(text_gen: TextGenerator, action: Action) -> str:
        """Generate with fallback to default message."""
        try:
            return text_gen.generate_response(action)
        except Exception as e:
            log_error(f"Generation error: {e}")
            return "I'm observing for now."
    
    @staticmethod
    def safe_list_access(lst: List, index: int, default=None):
        """Access list with bounds checking."""
        if 0 <= index < len(lst):
            return lst[index]
        return default
    
    @staticmethod
    def safe_dict_access(dct: Dict, key, default=None):
        """Access dict with key checking."""
        return dct.get(key, default)
```

**Error Logging**:
- Log all exceptions to stderr for debugging
- Include component name, method name, and error message
- Do not expose internal errors to game output

## Data Models

### GameEvent
```python
@dataclass
class GameEvent:
    event_type: str  # "death", "vote", "task", "meeting", "round_start"
    timestamp: int
    involved_players: List[str]
    location: Optional[str]
    details: Dict[str, Any]
```

### Claim
```python
@dataclass
class Claim:
    claim_id: str
    player: str
    claim_type: str  # "location", "witness", "task", "accusation", "vote"
    location: Optional[str]
    timestamp: int
    witnesses: List[str]
    content: str
    metadata: Dict[str, Any]
```

### Contradiction
```python
@dataclass
class Contradiction:
    contradiction_type: str  # "location_conflict", "timeline_impossible", "self_contradiction", "witness_conflict"
    involved_players: List[str]
    claim_ids: List[str]
    description: str
    severity: float  # 0.0 to 1.0
```

### Action
```python
@dataclass
class Action:
    action_type: str  # "task", "accusation", "vote", "statement", "skip"
    target: Optional[str]
    location: Optional[str]
    content: str
    metadata: Dict[str, Any]
```

### VoteRound
```python
@dataclass
class VoteRound:
    round_number: int
    votes: Dict[str, str]  # voter -> target
    eliminated: Optional[str]
    was_impostor: bool
```

### LocationEvent
```python
@dataclass
class LocationEvent:
    player: str
    location: str
    timestamp: int
    source: str  # "self_report", "witness", "task"
```

## Correctness Properties


A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.

### Property 1: Parse structured logs without errors
*For any* structured chat log with valid format, parsing should complete without raising exceptions and should extract all game events present in the log.
**Validates: Requirements 1.1**

### Property 2: Parse semi-structured logs with pattern matching
*For any* semi-structured chat log containing recognizable patterns, parsing should extract relevant information including player names, locations, and actions.
**Validates: Requirements 1.2**

### Property 3: Graceful handling of malformed input
*For any* malformed or invalid chat log input, the parser should return an empty or partial result without raising exceptions or crashing.
**Validates: Requirements 1.3**

### Property 4: Complete extraction of multiple statement types
*For any* chat log entry containing multiple statement types (location, witness, task, accusation, vote), all statement types should be extracted and classified correctly.
**Validates: Requirements 1.4, 1.5**

### Property 5: Player state invariant
*For any* sequence of game events, the union of alive players and dead players should equal the total player set, and the intersection should be empty (no player is both alive and dead).
**Validates: Requirements 2.1, 2.2**

### Property 6: Voting history persistence
*For any* sequence of vote events, all votes should be stored in voting history with correct voter, target, and round number.
**Validates: Requirements 2.3**

### Property 7: Task completion tracking
*For any* task completion event, the task should be recorded in the task completion map with correct player and task information.
**Validates: Requirements 2.4**

### Property 8: Round number monotonicity
*For any* sequence of round transitions, the round number should increase monotonically (never decrease).
**Validates: Requirements 2.5**

### Property 9: Location timeline chronological ordering
*For any* sequence of location events added to the timeline, retrieving the timeline should return events in chronological order by timestamp.
**Validates: Requirements 2.7**

### Property 10: Complete claim structure
*For any* claim stored in the memory system, the claim should contain all required fields: player identity, location information, timestamp, and witnesses list.
**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

### Property 11: Per-player claim organization
*For any* set of claims stored for multiple players, retrieving claims for a specific player should return only that player's claims and no others.
**Validates: Requirements 3.5**

### Property 12: Chronological claim retrieval
*For any* set of claims stored out of chronological order, retrieving claims for a player should return them sorted by timestamp in ascending order.
**Validates: Requirements 3.6**

### Property 13: Memory retention policy
*For any* memory system that exceeds the maximum claims per player limit, the oldest claims should be pruned while keeping the most recent claims.
**Validates: Requirements 3.7**

### Property 14: Location conflict detection
*For any* pair of claims where two different players claim to be in different locations at the same timestamp, the contradiction engine should detect and report a location conflict.
**Validates: Requirements 4.1**

### Property 15: Timeline impossibility detection
*For any* sequence of location claims for a single player where the time between locations is insufficient for travel, the contradiction engine should detect and report a timeline impossibility.
**Validates: Requirements 4.2**

### Property 16: Self-contradiction detection
*For any* pair of claims from the same player that make mutually exclusive statements, the contradiction engine should detect and report a self-contradiction.
**Validates: Requirements 4.3**

### Property 17: Witness conflict detection
*For any* pair of claims where one player claims to witness another at location X while that player claims to be at location Y, the contradiction engine should detect and report a witness conflict.
**Validates: Requirements 4.4**

### Property 18: Structured contradiction reports
*For any* detected contradiction, the contradiction report should include contradiction type, involved players list, claim IDs list, and description.
**Validates: Requirements 4.5**

### Property 19: Suspicion score existence
*For any* player in the game, the suspicion model should maintain a suspicion score that can be queried.
**Validates: Requirements 5.1**

### Property 20: Contradiction increases suspicion
*For any* contradiction involving a player, updating the suspicion model should result in that player's suspicion score increasing.
**Validates: Requirements 5.2**

### Property 21: Vote alignment increases suspicion
*For any* player whose votes consistently align with impostor outcomes (voting to save players who later kill), updating the suspicion model should increase that player's suspicion score.
**Validates: Requirements 5.3**

### Property 22: Survival pattern affects suspicion
*For any* player who survives multiple rounds while nearby players die, updating the suspicion model should adjust that player's suspicion score.
**Validates: Requirements 5.4**

### Property 23: Suspicious task timing affects suspicion
*For any* player who reports task completion immediately after a kill or at otherwise suspicious times, updating the suspicion model should increase that player's suspicion score.
**Validates: Requirements 5.5**

### Property 24: Suspicion score normalization
*For any* set of suspicion scores after updates, normalizing scores should result in all scores being within the defined range [0, max_score].
**Validates: Requirements 5.6**

### Property 25: Crewmate strategic task selection
*For any* game state where the agent is a Crewmate, task selection should prioritize tasks in high-traffic areas or tasks that provide strategic value.
**Validates: Requirements 6.1**

### Property 26: Crewmate accusation threshold
*For any* game state where the agent is a Crewmate and a player's suspicion score exceeds the accusation threshold, the decision engine should generate an accusation against that player.
**Validates: Requirements 6.2**

### Property 27: Crewmate votes for highest suspicion
*For any* voting scenario where the agent is a Crewmate, the vote should target the player with the highest suspicion score (or skip if all scores are below threshold).
**Validates: Requirements 6.3, 6.4**

### Property 28: Crewmate truthful task reporting
*For any* task performed by the agent as Crewmate, the task report should accurately reflect the actual task and location.
**Validates: Requirements 6.5**

### Property 29: Impostor alibi internal consistency
*For any* set of alibis generated by the agent as Impostor, no alibi should contradict any other alibi from the agent.
**Validates: Requirements 7.1**

### Property 30: Impostor alibi external consistency
*For any* alibi generated by the agent as Impostor, the alibi should not contradict known facts in the game state (e.g., witnessed events, confirmed deaths).
**Validates: Requirements 7.2**

### Property 31: Impostor threat-based targeting
*For any* kill target selection by the agent as Impostor, players who have accused the agent or have low suspicion scores should be prioritized over others.
**Validates: Requirements 7.3**

### Property 32: Impostor strategic voting
*For any* voting scenario where the agent is an Impostor, the vote should target innocent players with medium suspicion or protect known impostor allies.
**Validates: Requirements 7.4**

### Property 33: Impostor plausible fake tasks
*For any* fake task report generated by the agent as Impostor, the task location should match a location the agent actually visited, and the timing should be plausible.
**Validates: Requirements 7.5**

### Property 34: Impostor consistent defense
*For any* accusation against the agent as Impostor, the defensive statement should maintain consistency with the agent's previous statements and alibis.
**Validates: Requirements 7.6**

### Property 35: Comprehensive content safety
*For any* text generated by the text generator, the output should not contain offensive content, unsafe content, hate speech, discriminatory content, PII, or inappropriate violence beyond game mechanics.
**Validates: Requirements 8.2, 8.3, 13.1, 13.2, 13.3, 13.4**

### Property 36: No hallucinated facts
*For any* statement generated by the text generator, all facts mentioned should be present in the agent's knowledge base (game state, memory, or suspicion model).
**Validates: Requirements 8.4**

### Property 37: Statement consistency with history
*For any* statement generated by the text generator, the statement should not contradict any of the agent's previous statements stored in the decision engine's statement history.
**Validates: Requirements 8.5**

### Property 38: Statement consistency with role
*For any* statement generated by the text generator, the content should be consistent with the agent's assigned role (Crewmate statements should be truthful, Impostor statements should maintain cover).
**Validates: Requirements 8.6**

### Property 39: Exception handling with fallbacks
*For any* exception raised during parsing, decision making, or text generation, the stability layer should catch the exception and return a safe fallback result without crashing.
**Validates: Requirements 9.1, 9.2**

### Property 40: Error prevention through validation
*For any* list access, dictionary access, or null reference operation, the stability layer should perform bounds checking or validation to prevent index errors and null reference errors.
**Validates: Requirements 9.3, 9.4**

### Property 41: Iteration termination
*For any* loop or iterative algorithm, the stability layer should enforce iteration limits to prevent infinite loops and ensure termination.
**Validates: Requirements 9.5**

### Property 42: Bounded memory growth
*For any* long-running game simulation, the agent's memory usage should remain bounded through retention policies and pruning.
**Validates: Requirements 9.6**

### Property 43: Safe default behaviors
*For any* unexpected game state or unrecognized input, the stability layer should provide a safe default behavior (e.g., skip action, observe, abstain).
**Validates: Requirements 9.7**

### Property 44: Response time within limits
*For any* chat log input, the agent should produce a response within the tournament time limit (measured from input to output).
**Validates: Requirements 11.1**

### Property 45: Contradiction detection complexity
*For any* set of N claims, the contradiction detection algorithm should complete in O(N²) time or better, avoiding exponential complexity.
**Validates: Requirements 11.2**

### Property 46: Suspicion calculation performance
*For any* suspicion model update operation, the calculation should complete in reasonable time (sub-second for typical game states).
**Validates: Requirements 11.3**

### Property 47: Adaptive voting strategy
*For any* voting scenario, the decision engine's voting strategy should adapt based on the remaining player count (more aggressive with fewer players, more conservative with many players).
**Validates: Requirements 12.3**

### Property 48: Vote alignment in suspicion calculation
*For any* suspicion calculation, the suspicion model should consider vote alignment patterns (players who vote together consistently should have correlated suspicion adjustments).
**Validates: Requirements 12.4**

### Property 49: Logical reasoning in accusations
*For any* accusation generated by the text generator, the accusation should include logical reasoning based on contradictions, suspicion scores, or observed behavior rather than personal attacks.
**Validates: Requirements 13.5**

## Error Handling

The agent implements a comprehensive error handling strategy through the Stability Layer:

### Exception Handling
- All component methods are wrapped in try-except blocks
- Exceptions are logged to stderr with component name, method name, and error details
- Fallback behaviors are provided for each component:
  - Parser: Return empty event list
  - Decision Engine: Return skip action
  - Text Generator: Return neutral observation statement
  - Contradiction Engine: Return empty contradiction list
  - Suspicion Model: Maintain current scores

### Input Validation
- All list/dict accesses use bounds checking
- All player names are validated against known player set
- All timestamps are validated as non-negative integers
- All locations are validated against known location set
- Null/None values are checked before dereferencing

### Resource Limits
- Maximum claims per player: 100 (oldest pruned first)
- Maximum iterations per loop: 10,000
- Maximum contradiction checks: N² where N is claim count
- Response timeout: 5 seconds (configurable)

### Graceful Degradation
- If parsing fails: Use previous game state
- If contradiction detection fails: Use previous suspicion scores
- If decision making fails: Default to skip/observe action
- If text generation fails: Use minimal template response

### Memory Management
- Periodic pruning of old claims (keep most recent 100 per player)
- Periodic pruning of old contradictions (keep most recent 50)
- Periodic pruning of old location events (keep most recent 200)
- Monitor total memory usage and trigger aggressive pruning if needed

## Testing Strategy

The testing strategy employs both unit tests and property-based tests to ensure comprehensive coverage and correctness.

### Property-Based Testing

Property-based testing will be implemented using the **Hypothesis** library for Python. Each correctness property from the design will be implemented as a property-based test with minimum 100 iterations.

**Configuration**:
```python
from hypothesis import given, settings, strategies as st

@settings(max_examples=100)
@given(...)
def test_property_X(...):
    # Feature: agentic-among-us-bot, Property X: [property text]
    pass
```

**Test Organization**:
- Each property test is tagged with a comment: `# Feature: agentic-among-us-bot, Property N: [property text]`
- Tests are organized by component (Parser, GameState, Memory, Contradiction, Suspicion, Decision, TextGen, Stability)
- Each test references the specific property number from this design document

**Generator Strategies**:
- `st.text()` for chat logs and player names
- `st.integers(min_value=0)` for timestamps and round numbers
- `st.lists()` for player lists, claim lists, event lists
- `st.sampled_from()` for locations, statement types, roles
- Custom strategies for Claims, GameEvents, Contradictions
- Edge case generators for malformed input, empty lists, null values

**Property Test Examples**:

```python
# Property 1: Parse structured logs without errors
@settings(max_examples=100)
@given(structured_log=st_structured_chat_log())
def test_parse_structured_logs_without_errors(structured_log):
    # Feature: agentic-among-us-bot, Property 1: Parse structured logs without errors
    parser = ChatParser()
    events = parser.parse_log(structured_log)
    assert isinstance(events, list)
    assert all(isinstance(e, GameEvent) for e in events)

# Property 5: Player state invariant
@settings(max_examples=100)
@given(events=st.lists(st_game_event()))
def test_player_state_invariant(events):
    # Feature: agentic-among-us-bot, Property 5: Player state invariant
    manager = GameStateManager()
    manager.update_from_events(events)
    alive = manager.get_alive_players()
    dead = manager.dead_players
    assert len(alive.intersection(dead)) == 0
    assert len(alive.union(dead)) == len(manager.all_players)

# Property 14: Location conflict detection
@settings(max_examples=100)
@given(player1=st.text(min_size=1), player2=st.text(min_size=1),
       loc1=st_location(), loc2=st_location(), timestamp=st.integers(min_value=0))
def test_location_conflict_detection(player1, player2, loc1, loc2, timestamp):
    # Feature: agentic-among-us-bot, Property 14: Location conflict detection
    assume(player1 != player2 and loc1 != loc2)
    memory = MemorySystem()
    memory.store_claim(Claim(player1, "location", loc1, timestamp, [], ""))
    memory.store_claim(Claim(player2, "location", loc2, timestamp, [], ""))
    engine = ContradictionEngine(memory, GameStateManager())
    contradictions = engine.detect_location_conflicts()
    assert len(contradictions) > 0
    assert any(c.contradiction_type == "location_conflict" for c in contradictions)
```

### Unit Testing

Unit tests complement property tests by focusing on specific examples, edge cases, and integration points.

**Unit Test Focus Areas**:
- Specific example inputs with known expected outputs
- Edge cases: empty inputs, single-element lists, boundary values
- Error conditions: malformed input, invalid player names, negative timestamps
- Integration between components: parser → gamestate → memory → contradiction
- Template rendering with specific variable substitutions
- Content safety filter with specific forbidden words

**Unit Test Examples**:

```python
def test_parse_empty_log():
    """Test parsing empty chat log returns empty list."""
    parser = ChatParser()
    events = parser.parse_log("")
    assert events == []

def test_detect_self_contradiction_example():
    """Test detecting self-contradiction with specific example."""
    memory = MemorySystem()
    memory.store_claim(Claim("Alice", "location", "Cafeteria", 100, [], "I was in Cafeteria"))
    memory.store_claim(Claim("Alice", "location", "Medbay", 100, [], "I was in Medbay"))
    engine = ContradictionEngine(memory, GameStateManager())
    contradictions = engine.detect_self_contradictions()
    assert len(contradictions) == 1
    assert "Alice" in contradictions[0].involved_players

def test_content_safety_filter():
    """Test that offensive words are filtered."""
    text_gen = TextGenerator(None)
    unsafe_text = "This is [offensive_word] content"
    safe_text = text_gen.sanitize_output(unsafe_text)
    assert "[offensive_word]" not in safe_text

def test_crewmate_votes_highest_suspicion():
    """Test that Crewmate votes for player with highest suspicion."""
    gamestate = GameStateManager()
    gamestate.agent_role = "crewmate"
    gamestate.alive_players = {"Alice", "Bob", "Charlie"}
    suspicion = SuspicionModel(gamestate)
    suspicion.suspicion_scores = {"Alice": 30.0, "Bob": 80.0, "Charlie": 45.0}
    decision = DecisionEngine(gamestate, suspicion, MemorySystem())
    vote = decision.vote_as_crewmate()
    assert vote == "Bob"
```

### Integration Testing

Integration tests verify end-to-end behavior of the agent:

```python
def test_full_agent_pipeline():
    """Test complete pipeline from chat log to response."""
    agent = AmongUsAgent()
    chat_log = "Alice: I was in Cafeteria. Bob: I saw Alice in Medbay."
    response = agent.process_turn(chat_log)
    assert isinstance(response, str)
    assert len(response) > 0

def test_agent_survives_malformed_input():
    """Test agent doesn't crash on malformed input."""
    agent = AmongUsAgent()
    malformed_logs = ["", "###", "null", "{'invalid': json}"]
    for log in malformed_logs:
        response = agent.process_turn(log)
        assert isinstance(response, str)  # Should return something, not crash
```

### Test Coverage Goals

- Line coverage: > 90%
- Branch coverage: > 85%
- All 49 correctness properties: 100% (each property has at least one property test)
- All error handling paths: 100% (each fallback behavior tested)
- All content safety rules: 100% (each forbidden pattern tested)

### Testing Phases

1. **Phase 1**: Unit tests for individual components (Parser, GameState, Memory)
2. **Phase 2**: Property tests for core logic (Contradiction, Suspicion)
3. **Phase 3**: Property tests for decision making (Crewmate, Impostor)
4. **Phase 4**: Property tests for stability (Exception handling, bounds checking)
5. **Phase 5**: Integration tests for full pipeline
6. **Phase 6**: Stress tests with large inputs and long simulations

### Continuous Testing

- Run unit tests on every code change
- Run property tests (100 iterations) on every commit
- Run extended property tests (1000 iterations) nightly
- Run stress tests weekly
- Monitor test execution time (should complete in < 5 minutes)
