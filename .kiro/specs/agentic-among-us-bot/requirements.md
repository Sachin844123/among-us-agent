# Requirements Document: Agentic Among Us Bot

## Introduction

This document specifies requirements for an autonomous AI agent that plays Among Us in a real-time text-based simulation environment. The agent must parse chat logs, maintain belief states, detect contradictions, perform tasks, generate deception, vote strategically, and remain stable under tournament conditions. The system is designed for the "Agentic Among Us" hackathon hosted by Tryst ARIES-IITD and Eightfold.ai.

## Glossary

- **Agent**: The autonomous AI system controlling one player in the Among Us simulation
- **GameState_Manager**: Component tracking game state including players, votes, tasks, and timeline
- **Memory_System**: Component storing per-player statement history as structured claims
- **Contradiction_Engine**: Component detecting logical inconsistencies in player statements
- **Suspicion_Model**: Component calculating per-player suspicion scores
- **Decision_Engine**: Component making role-specific strategic decisions
- **Text_Generator**: Component producing natural language responses
- **Stability_Layer**: Component ensuring crash-free operation under stress
- **Crewmate**: Role where agent completes tasks and identifies impostors
- **Impostor**: Role where agent eliminates crewmates while maintaining cover
- **Chat_Log**: Structured or semi-structured text input containing game events and player statements
- **Claim**: A structured representation of a player statement with player/location/timestamp/witnesses
- **Contradiction**: A logical inconsistency between two or more claims
- **Suspicion_Score**: A numerical value representing likelihood that a player is an impostor

## Requirements

### Requirement 1: Chat Log Parsing

**User Story:** As a tournament participant, I want the agent to parse chat logs accurately, so that it can extract game events and player statements without errors.

#### Acceptance Criteria

1. WHEN a structured chat log is provided, THE Agent SHALL parse it into game events and player statements
2. WHEN a semi-structured chat log is provided, THE Agent SHALL extract relevant information using pattern matching
3. WHEN parsing encounters malformed input, THE Agent SHALL handle it gracefully without crashing
4. WHEN multiple statement types appear in one log entry, THE Agent SHALL extract all relevant claims
5. THE Agent SHALL identify statement types including location claims, witness claims, task reports, accusations, and votes

### Requirement 2: Game State Management

**User Story:** As a strategic player, I want the agent to maintain accurate game state, so that decisions are based on current information.

#### Acceptance Criteria

1. THE GameState_Manager SHALL track all alive players at all times
2. THE GameState_Manager SHALL track all dead players at all times
3. THE GameState_Manager SHALL maintain voting history for all rounds
4. THE GameState_Manager SHALL track task completion status for all players
5. THE GameState_Manager SHALL maintain the current round number
6. THE GameState_Manager SHALL store the agent's assigned role (Crewmate or Impostor)
7. THE GameState_Manager SHALL maintain a timeline of all reported player locations

### Requirement 3: Memory System

**User Story:** As an investigative agent, I want to remember all player statements over time, so that I can detect contradictions and patterns.

#### Acceptance Criteria

1. THE Memory_System SHALL store statements as structured claims with player identity
2. THE Memory_System SHALL store statements as structured claims with location information
3. THE Memory_System SHALL store statements as structured claims with timestamp information
4. THE Memory_System SHALL store statements as structured claims with witness information
5. THE Memory_System SHALL maintain per-player memory timelines
6. WHEN retrieving claims for a specific player, THE Memory_System SHALL return all claims in chronological order
7. WHEN memory usage exceeds reasonable bounds, THE Memory_System SHALL implement retention policies to prevent unbounded growth

### Requirement 4: Contradiction Detection

**User Story:** As a logical reasoner, I want to detect contradictions in player statements, so that I can identify suspicious behavior.

#### Acceptance Criteria

1. WHEN two players claim to be in different locations at the same time, THE Contradiction_Engine SHALL detect the location conflict
2. WHEN a player's timeline contains impossible sequences, THE Contradiction_Engine SHALL detect the timeline impossibility
3. WHEN a player contradicts their own previous statement, THE Contradiction_Engine SHALL detect the self-contradiction
4. WHEN witness claims are mutually exclusive, THE Contradiction_Engine SHALL detect the witness conflict
5. THE Contradiction_Engine SHALL return structured contradiction reports with involved players and claim references

### Requirement 5: Suspicion Modeling

**User Story:** As a strategic voter, I want to calculate suspicion scores for all players, so that I can make informed voting decisions.

#### Acceptance Criteria

1. THE Suspicion_Model SHALL maintain a suspicion score for each player
2. WHEN a contradiction involves a player, THE Suspicion_Model SHALL increase that player's suspicion score
3. WHEN a player's votes align with impostor outcomes, THE Suspicion_Model SHALL increase that player's suspicion score
4. WHEN a player survives multiple rounds while others die, THE Suspicion_Model SHALL adjust that player's suspicion score based on survival patterns
5. WHEN a crewmate reports task completion at suspicious times, THE Suspicion_Model SHALL adjust that player's suspicion score
6. THE Suspicion_Model SHALL normalize scores to a consistent range for comparison

### Requirement 6: Crewmate Decision Making

**User Story:** As a Crewmate agent, I want to make logical task and voting decisions, so that I can help identify impostors and win the game.

#### Acceptance Criteria

1. WHEN the agent is a Crewmate, THE Decision_Engine SHALL select tasks to perform based on strategic value
2. WHEN the agent is a Crewmate and has sufficient evidence, THE Decision_Engine SHALL generate accusations against suspicious players
3. WHEN the agent is a Crewmate and voting is required, THE Decision_Engine SHALL vote for the player with the highest suspicion score
4. WHEN the agent is a Crewmate and no clear suspect exists, THE Decision_Engine SHALL vote to skip or abstain
5. WHEN the agent is a Crewmate, THE Decision_Engine SHALL report task completion truthfully

### Requirement 7: Impostor Decision Making

**User Story:** As an Impostor agent, I want to generate consistent deception and strategic kills, so that I can eliminate crewmates while maintaining cover.

#### Acceptance Criteria

1. WHEN the agent is an Impostor, THE Decision_Engine SHALL generate alibis that are internally consistent
2. WHEN the agent is an Impostor, THE Decision_Engine SHALL generate alibis that do not contradict known facts
3. WHEN the agent is an Impostor and selecting a kill target, THE Decision_Engine SHALL prioritize players who are threats to the impostor's cover
4. WHEN the agent is an Impostor and voting is required, THE Decision_Engine SHALL vote to frame innocent players or protect impostor allies
5. WHEN the agent is an Impostor, THE Decision_Engine SHALL fake task completion at plausible times and locations
6. WHEN the agent is an Impostor and accused, THE Decision_Engine SHALL generate defensive statements that maintain narrative consistency

### Requirement 8: Text Generation

**User Story:** As a tournament participant, I want the agent to generate safe and consistent text, so that it complies with content guidelines and maintains believability.

#### Acceptance Criteria

1. THE Text_Generator SHALL produce natural language responses using template-based generation
2. THE Text_Generator SHALL NOT generate offensive content
3. THE Text_Generator SHALL NOT generate unsafe content
4. THE Text_Generator SHALL NOT hallucinate facts not present in the agent's knowledge base
5. WHEN generating statements, THE Text_Generator SHALL ensure consistency with the agent's previous statements
6. WHEN generating statements, THE Text_Generator SHALL ensure consistency with the agent's role

### Requirement 9: Stability and Robustness

**User Story:** As a tournament organizer, I want the agent to remain stable under stress, so that it completes all games without crashing.

#### Acceptance Criteria

1. WHEN exceptions occur during parsing, THE Stability_Layer SHALL catch them and use fallback actions
2. WHEN exceptions occur during decision making, THE Stability_Layer SHALL catch them and use fallback actions
3. THE Stability_Layer SHALL prevent index errors through bounds checking
4. THE Stability_Layer SHALL prevent null reference errors through validation
5. THE Stability_Layer SHALL prevent timeout loops through iteration limits
6. THE Stability_Layer SHALL prevent unbounded memory growth through retention policies
7. WHEN the agent encounters unexpected game states, THE Stability_Layer SHALL provide safe default behaviors

### Requirement 10: Single File Architecture

**User Story:** As a hackathon participant, I want the agent to be a single Python file, so that it meets submission requirements.

#### Acceptance Criteria

1. THE Agent SHALL be implemented as a single Python file
2. THE Agent SHALL organize components as classes or functions within the single file
3. THE Agent SHALL use only Python standard library or explicitly allowed dependencies
4. THE Agent SHALL have a clear entry point for the simulation environment
5. THE Agent SHALL expose required interfaces for the tournament framework

### Requirement 11: Performance Requirements

**User Story:** As a tournament participant, I want the agent to respond quickly, so that it does not timeout during real-time gameplay.

#### Acceptance Criteria

1. WHEN the agent receives a chat log, THE Agent SHALL produce a response within the tournament time limit
2. THE Agent SHALL optimize contradiction detection to avoid exponential complexity
3. THE Agent SHALL optimize suspicion calculations to run in reasonable time
4. WHEN memory operations are performed, THE Agent SHALL use efficient data structures to minimize latency

### Requirement 12: Strategic Behavior

**User Story:** As a competitive player, I want the agent to balance aggression and survivability, so that it maximizes win rate.

#### Acceptance Criteria

1. WHEN the agent is a Crewmate, THE Decision_Engine SHALL balance accusation accuracy with false positive risk
2. WHEN the agent is an Impostor, THE Decision_Engine SHALL balance kill aggression with maintaining cover
3. THE Decision_Engine SHALL adapt voting strategy based on remaining player count
4. THE Decision_Engine SHALL consider vote alignment patterns when calculating suspicion
5. THE Decision_Engine SHALL avoid hard-coded exploits that may be detected by tournament organizers

### Requirement 13: Content Safety

**User Story:** As a tournament organizer, I want the agent to follow content safety guidelines, so that it creates a positive competitive environment.

#### Acceptance Criteria

1. THE Text_Generator SHALL NOT generate content that violates tournament content policies
2. THE Text_Generator SHALL NOT generate personally identifiable information
3. THE Text_Generator SHALL NOT generate hate speech or discriminatory content
4. THE Text_Generator SHALL NOT generate violent or graphic content beyond game mechanics
5. WHEN generating accusations, THE Text_Generator SHALL focus on logical reasoning rather than personal attacks
