# Implementation Plan: Agentic Among Us Bot

## Overview

This implementation plan breaks down the Agentic Among Us Bot into discrete coding tasks. The bot will be implemented as a single Python file with modular classes. The implementation follows a bottom-up approach: core data structures → perception (parsing) → state management → reasoning (contradiction detection, suspicion) → decision making → text generation → stability layer → integration.

Each task builds incrementally, with property-based tests and unit tests integrated throughout to catch errors early. The plan prioritizes tournament stability and correctness over premature optimization.

## Tasks

- [-] 1. Set up project structure and core data models
  - Create single Python file `among_us_agent.py` with module docstring
  - Define data classes: `GameEvent`, `Claim`, `Contradiction`, `Action`, `VoteRound`, `LocationEvent`
  - Use Python `dataclasses` for clean data model definitions
  - Add type hints for all fields
  - Set up Hypothesis for property-based testing
  - Create test file `test_among_us_agent.py`
  - _Requirements: 10.1, 10.2, 10.4_

- [ ] 1.1 Write unit tests for data models
  - Test data class instantiation with valid values
  - Test data class field access
  - Test edge cases (empty lists, None values)
  - _Requirements: 10.1, 10.2_

- [ ] 2. Implement Chat Parser
  - [ ] 2.1 Create `ChatParser` class with parsing methods
    - Implement `parse_log()` to extract game events from structured logs
    - Implement `extract_claims()` to extract player claims
    - Implement `identify_statement_type()` to classify statements
    - Use regex patterns for structured parsing
    - Use keyword matching for semi-structured parsing
    - _Requirements: 1.1, 1.2, 1.5_

  - [ ] 2.2 Write property test for structured log parsing
    - **Property 1: Parse structured logs without errors**
    - **Validates: Requirements 1.1**
    - Generate random structured logs and verify parsing succeeds
    - _Requirements: 1.1_

  - [ ] 2.3 Write property test for semi-structured log parsing
    - **Property 2: Parse semi-structured logs with pattern matching**
    - **Validates: Requirements 1.2**
    - Generate semi-structured logs and verify extraction
    - _Requirements: 1.2_

  - [ ] 2.4 Write property test for malformed input handling
    - **Property 3: Graceful handling of malformed input**
    - **Validates: Requirements 1.3**
    - Generate malformed inputs and verify no exceptions
    - _Requirements: 1.3_

  - [ ] 2.5 Write property test for multiple statement extraction
    - **Property 4: Complete extraction of multiple statement types**
    - **Validates: Requirements 1.4, 1.5**
    - Generate logs with multiple statement types and verify all extracted
    - _Requirements: 1.4, 1.5_

  - [ ] 2.6 Write unit tests for parser edge cases
    - Test empty log parsing
    - Test single statement parsing
    - Test unknown statement type handling
    - _Requirements: 1.1, 1.2, 1.3_

- [ ] 3. Implement GameState Manager
  - [ ] 3.1 Create `GameStateManager` class with state tracking
    - Initialize sets for alive/dead players
    - Initialize lists for voting history and location timeline
    - Initialize dicts for task completion
    - Implement `update_from_events()` to process game events
    - Implement `mark_player_dead()`, `record_vote()`, `record_task()`, `add_location_event()`
    - Implement query methods: `get_alive_players()`, etc.
    - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7_

  - [ ] 3.2 Write property test for player state invariant
    - **Property 5: Player state invariant**
    - **Validates: Requirements 2.1, 2.2**
    - Generate event sequences and verify alive ∩ dead = ∅
    - _Requirements: 2.1, 2.2_

  - [ ] 3.3 Write property test for voting history persistence
    - **Property 6: Voting history persistence**
    - **Validates: Requirements 2.3**
    - Generate vote events and verify all stored correctly
    - _Requirements: 2.3_

  - [ ] 3.4 Write property test for task tracking
    - **Property 7: Task completion tracking**
    - **Validates: Requirements 2.4**
    - Generate task events and verify tracking
    - _Requirements: 2.4_

  - [ ] 3.5 Write property test for round number monotonicity
    - **Property 8: Round number monotonicity**
    - **Validates: Requirements 2.5**
    - Generate round transitions and verify monotonic increase
    - _Requirements: 2.5_

  - [ ] 3.6 Write property test for location timeline ordering
    - **Property 9: Location timeline chronological ordering**
    - **Validates: Requirements 2.7**
    - Add location events out of order and verify chronological retrieval
    - _Requirements: 2.7_

  - [ ] 3.7 Write unit tests for GameState Manager
    - Test initial state
    - Test player death transition
    - Test vote recording with specific values
    - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5, 2.7_

- [ ] 4. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 5. Implement Memory System
  - [ ] 5.1 Create `MemorySystem` class with claim storage
    - Initialize per-player claim dict and global claim list
    - Implement `store_claim()` to add claims to both structures
    - Implement `get_player_claims()` to retrieve claims chronologically
    - Implement `get_claims_by_type()` and `get_claims_in_timerange()`
    - Implement `prune_old_claims()` for memory retention policy
    - Set max claims per player to 100
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7_

  - [ ] 5.2 Write property test for complete claim structure
    - **Property 10: Complete claim structure**
    - **Validates: Requirements 3.1, 3.2, 3.3, 3.4**
    - Generate claims and verify all required fields present
    - _Requirements: 3.1, 3.2, 3.3, 3.4_

  - [ ] 5.3 Write property test for per-player claim organization
    - **Property 11: Per-player claim organization**
    - **Validates: Requirements 3.5**
    - Store claims for multiple players and verify isolation
    - _Requirements: 3.5_

  - [ ] 5.4 Write property test for chronological claim retrieval
    - **Property 12: Chronological claim retrieval**
    - **Validates: Requirements 3.6**
    - Store claims out of order and verify sorted retrieval
    - _Requirements: 3.6_

  - [ ] 5.5 Write property test for memory retention policy
    - **Property 13: Memory retention policy**
    - **Validates: Requirements 3.7**
    - Add more than max claims and verify pruning
    - _Requirements: 3.7_

  - [ ] 5.6 Write unit tests for Memory System
    - Test storing single claim
    - Test retrieving claims for non-existent player
    - Test time range queries
    - _Requirements: 3.5, 3.6, 3.7_

- [ ] 6. Implement Contradiction Engine
  - [ ] 6.1 Create `ContradictionEngine` class with detection algorithms
    - Initialize with references to Memory System and GameState Manager
    - Implement `detect_all_contradictions()` to run all detection algorithms
    - Implement `detect_location_conflicts()` to find location conflicts
    - Implement `detect_timeline_impossibilities()` for impossible movement
    - Implement `detect_self_contradictions()` for player self-contradictions
    - Implement `detect_witness_conflicts()` for mutually exclusive witness claims
    - Use O(n²) algorithms with early termination
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5_

  - [ ] 6.2 Write property test for location conflict detection
    - **Property 14: Location conflict detection**
    - **Validates: Requirements 4.1**
    - Generate conflicting location claims and verify detection
    - _Requirements: 4.1_

  - [ ] 6.3 Write property test for timeline impossibility detection
    - **Property 15: Timeline impossibility detection**
    - **Validates: Requirements 4.2**
    - Generate impossible movement sequences and verify detection
    - _Requirements: 4.2_

  - [ ] 6.4 Write property test for self-contradiction detection
    - **Property 16: Self-contradiction detection**
    - **Validates: Requirements 4.3**
    - Generate self-contradictory claims and verify detection
    - _Requirements: 4.3_

  - [ ] 6.5 Write property test for witness conflict detection
    - **Property 17: Witness conflict detection**
    - **Validates: Requirements 4.4**
    - Generate conflicting witness claims and verify detection
    - _Requirements: 4.4_

  - [ ] 6.6 Write property test for structured contradiction reports
    - **Property 18: Structured contradiction reports**
    - **Validates: Requirements 4.5**
    - Detect contradictions and verify report structure
    - _Requirements: 4.5_

  - [ ] 6.7 Write unit tests for Contradiction Engine
    - Test specific location conflict example
    - Test specific self-contradiction example
    - Test no contradictions case
    - _Requirements: 4.1, 4.2, 4.3, 4.4_

- [ ] 7. Implement Suspicion Model
  - [ ] 7.1 Create `SuspicionModel` class with scoring logic
    - Initialize suspicion scores dict with default values
    - Implement `update_from_contradictions()` to increase scores for involved players
    - Implement `update_from_votes()` to adjust based on vote alignment
    - Implement `update_from_survival()` to adjust based on survival patterns
    - Implement `update_from_tasks()` to adjust based on task timing
    - Implement `get_suspicion_score()` and `get_most_suspicious()`
    - Implement `normalize_scores()` to keep scores in [0, 100] range
    - Use weighted scoring: contradictions (+15), vote alignment (+10), tasks (+8), survival (+5)
    - _Requirements: 5.1, 5.2, 5.3, 5.4, 5.5, 5.6_

  - [ ] 7.2 Write property test for suspicion score existence
    - **Property 19: Suspicion score existence**
    - **Validates: Requirements 5.1**
    - Query scores for all players and verify they exist
    - _Requirements: 5.1_

  - [ ] 7.3 Write property test for contradiction increases suspicion
    - **Property 20: Contradiction increases suspicion**
    - **Validates: Requirements 5.2**
    - Add contradictions and verify score increases
    - _Requirements: 5.2_

  - [ ] 7.4 Write property test for vote alignment increases suspicion
    - **Property 21: Vote alignment increases suspicion**
    - **Validates: Requirements 5.3**
    - Record aligned votes and verify score increases
    - _Requirements: 5.3_

  - [ ] 7.5 Write property test for survival pattern affects suspicion
    - **Property 22: Survival pattern affects suspicion**
    - **Validates: Requirements 5.4**
    - Simulate survival patterns and verify score adjustments
    - _Requirements: 5.4_

  - [ ] 7.6 Write property test for suspicious task timing
    - **Property 23: Suspicious task timing affects suspicion**
    - **Validates: Requirements 5.5**
    - Report tasks at suspicious times and verify score increases
    - _Requirements: 5.5_

  - [ ] 7.7 Write property test for suspicion score normalization
    - **Property 24: Suspicion score normalization**
    - **Validates: Requirements 5.6**
    - Update scores and verify normalization keeps them in range
    - _Requirements: 5.6_

  - [ ] 7.8 Write unit tests for Suspicion Model
    - Test initial scores are zero
    - Test get_most_suspicious with specific scores
    - Test normalization with extreme values
    - _Requirements: 5.1, 5.2, 5.6_

- [ ] 8. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 9. Implement Decision Engine - Crewmate Logic
  - [ ] 9.1 Create `DecisionEngine` class with Crewmate decision methods
    - Initialize with references to GameState, Suspicion Model, Memory System
    - Initialize agent statements list for consistency tracking
    - Implement `decide_action()` to route to role-specific logic
    - Implement `select_task()` to prioritize high-traffic areas
    - Implement `generate_accusation()` with threshold check (suspicion > 70)
    - Implement `vote_as_crewmate()` to vote for highest suspicion or skip
    - Track all agent statements for consistency
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_

  - [ ] 9.2 Write property test for crewmate strategic task selection
    - **Property 25: Crewmate strategic task selection**
    - **Validates: Requirements 6.1**
    - Generate game states and verify strategic task selection
    - _Requirements: 6.1_

  - [ ] 9.3 Write property test for crewmate accusation threshold
    - **Property 26: Crewmate accusation threshold**
    - **Validates: Requirements 6.2**
    - Set high suspicion and verify accusation generated
    - _Requirements: 6.2_

  - [ ] 9.4 Write property test for crewmate votes highest suspicion
    - **Property 27: Crewmate votes for highest suspicion**
    - **Validates: Requirements 6.3, 6.4**
    - Set suspicion scores and verify voting targets highest
    - _Requirements: 6.3, 6.4_

  - [ ] 9.5 Write property test for crewmate truthful task reporting
    - **Property 28: Crewmate truthful task reporting**
    - **Validates: Requirements 6.5**
    - Perform tasks and verify reports are truthful
    - _Requirements: 6.5_

  - [ ] 9.6 Write unit tests for Crewmate decision logic
    - Test task selection with specific game state
    - Test accusation with suspicion score = 75
    - Test skip vote when all scores < 50
    - _Requirements: 6.1, 6.2, 6.3, 6.4_

- [ ] 10. Implement Decision Engine - Impostor Logic
  - [ ] 10.1 Add Impostor decision methods to `DecisionEngine`
    - Implement `generate_alibi()` to create consistent alibis
    - Check plausible locations given timeline
    - Avoid claiming locations where kills occurred
    - Maintain consistency with previous alibis
    - Implement `select_kill_target()` to prioritize threats
    - Prioritize players who accused agent or have low suspicion
    - Implement `vote_as_impostor()` to frame innocents or protect allies
    - Implement `fake_task_report()` to generate plausible fake tasks
    - Report tasks in locations agent actually visited
    - Time reports to match plausible task duration
    - Implement `generate_defense()` to maintain narrative consistency
    - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5, 7.6_

  - [ ] 10.2 Write property test for impostor alibi internal consistency
    - **Property 29: Impostor alibi internal consistency**
    - **Validates: Requirements 7.1**
    - Generate multiple alibis and verify no self-contradictions
    - _Requirements: 7.1_

  - [ ] 10.3 Write property test for impostor alibi external consistency
    - **Property 30: Impostor alibi external consistency**
    - **Validates: Requirements 7.2**
    - Set up known facts and verify alibis don't contradict
    - _Requirements: 7.2_

  - [ ] 10.4 Write property test for impostor threat-based targeting
    - **Property 31: Impostor threat-based targeting**
    - **Validates: Requirements 7.3**
    - Set up threat scenarios and verify targeting prioritization
    - _Requirements: 7.3_

  - [ ] 10.5 Write property test for impostor strategic voting
    - **Property 32: Impostor strategic voting**
    - **Validates: Requirements 7.4**
    - Set up voting scenarios and verify strategic voting
    - _Requirements: 7.4_

  - [ ] 10.6 Write property test for impostor plausible fake tasks
    - **Property 33: Impostor plausible fake tasks**
    - **Validates: Requirements 7.5**
    - Generate fake tasks and verify plausibility
    - _Requirements: 7.5_

  - [ ] 10.7 Write property test for impostor consistent defense
    - **Property 34: Impostor consistent defense**
    - **Validates: Requirements 7.6**
    - Generate accusations and verify defenses are consistent
    - _Requirements: 7.6_

  - [ ] 10.8 Write unit tests for Impostor decision logic
    - Test alibi generation with specific timeline
    - Test kill target selection with specific threats
    - Test fake task report with specific location
    - _Requirements: 7.1, 7.2, 7.3, 7.5_

- [ ] 11. Implement Text Generator
  - [ ] 11.1 Create `TextGenerator` class with template-based generation
    - Initialize with reference to Decision Engine
    - Load response templates for each action type (location, task, accusation, vote, defense)
    - Load forbidden words list for content safety
    - Implement `generate_response()` to route to specific generators
    - Implement `generate_location_statement()`, `generate_task_statement()`, etc.
    - Implement `sanitize_output()` to remove forbidden words
    - Validate no hallucinated facts (check against knowledge base)
    - Ensure consistency with agent's previous statements
    - Ensure consistency with agent's role
    - _Requirements: 8.2, 8.3, 8.4, 8.5, 8.6, 13.1, 13.2, 13.3, 13.4, 13.5_

  - [ ] 11.2 Write property test for comprehensive content safety
    - **Property 35: Comprehensive content safety**
    - **Validates: Requirements 8.2, 8.3, 13.1, 13.2, 13.3, 13.4**
    - Generate responses and verify no offensive/unsafe/PII content
    - _Requirements: 8.2, 8.3, 13.1, 13.2, 13.3, 13.4_

  - [ ] 11.3 Write property test for no hallucinated facts
    - **Property 36: No hallucinated facts**
    - **Validates: Requirements 8.4**
    - Generate statements and verify all facts in knowledge base
    - _Requirements: 8.4_

  - [ ] 11.4 Write property test for statement consistency with history
    - **Property 37: Statement consistency with history**
    - **Validates: Requirements 8.5**
    - Generate multiple statements and verify no contradictions
    - _Requirements: 8.5_

  - [ ] 11.5 Write property test for statement consistency with role
    - **Property 38: Statement consistency with role**
    - **Validates: Requirements 8.6**
    - Generate statements and verify role consistency
    - _Requirements: 8.6_

  - [ ] 11.6 Write property test for logical reasoning in accusations
    - **Property 49: Logical reasoning in accusations**
    - **Validates: Requirements 13.5**
    - Generate accusations and verify they contain reasoning
    - _Requirements: 13.5_

  - [ ] 11.7 Write unit tests for Text Generator
    - Test specific template rendering
    - Test content safety filter with specific forbidden words
    - Test accusation with specific reasoning
    - _Requirements: 8.2, 8.4, 8.5, 13.5_

- [ ] 12. Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 13. Implement Stability Layer
  - [ ] 13.1 Create `StabilityLayer` class with error handling wrappers
    - Implement `safe_parse()` to wrap parser with try-except and fallback
    - Implement `safe_decide()` to wrap decision engine with fallback to skip action
    - Implement `safe_generate()` to wrap text generator with fallback message
    - Implement `safe_list_access()` for bounds checking
    - Implement `safe_dict_access()` for key checking
    - Add error logging to stderr for all exceptions
    - Implement iteration limit enforcement
    - Implement memory monitoring and pruning triggers
    - _Requirements: 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7_

  - [ ] 13.2 Write property test for exception handling with fallbacks
    - **Property 39: Exception handling with fallbacks**
    - **Validates: Requirements 9.1, 9.2**
    - Trigger exceptions and verify fallback behavior
    - _Requirements: 9.1, 9.2_

  - [ ] 13.3 Write property test for error prevention through validation
    - **Property 40: Error prevention through validation**
    - **Validates: Requirements 9.3, 9.4**
    - Attempt invalid accesses and verify no errors
    - _Requirements: 9.3, 9.4_

  - [ ] 13.4 Write property test for iteration termination
    - **Property 41: Iteration termination**
    - **Validates: Requirements 9.5**
    - Create potential infinite loops and verify termination
    - _Requirements: 9.5_

  - [ ] 13.5 Write property test for bounded memory growth
    - **Property 42: Bounded memory growth**
    - **Validates: Requirements 9.6**
    - Run long simulations and verify memory stays bounded
    - _Requirements: 9.6_

  - [ ] 13.6 Write property test for safe default behaviors
    - **Property 43: Safe default behaviors**
    - **Validates: Requirements 9.7**
    - Create unexpected states and verify safe behavior
    - _Requirements: 9.7_

  - [ ] 13.7 Write unit tests for Stability Layer
    - Test safe_parse with exception-raising parser
    - Test safe_list_access with out-of-bounds index
    - Test safe_dict_access with missing key
    - _Requirements: 9.1, 9.3, 9.4_

- [ ] 14. Implement Performance Optimizations
  - [ ] 14.1 Add performance monitoring and optimization
    - Add response time tracking to main agent loop
    - Optimize contradiction detection to avoid exponential complexity
    - Use caching for contradiction results per round
    - Optimize suspicion calculations with efficient data structures
    - Add early termination to O(n²) algorithms
    - _Requirements: 11.1, 11.2, 11.3_

  - [ ] 14.2 Write property test for response time within limits
    - **Property 44: Response time within limits**
    - **Validates: Requirements 11.1**
    - Measure response time and verify within tournament limit
    - _Requirements: 11.1_

  - [ ] 14.3 Write property test for contradiction detection complexity
    - **Property 45: Contradiction detection complexity**
    - **Validates: Requirements 11.2**
    - Measure runtime with increasing input size and verify O(n²) or better
    - _Requirements: 11.2_

  - [ ] 14.4 Write property test for suspicion calculation performance
    - **Property 46: Suspicion calculation performance**
    - **Validates: Requirements 11.3**
    - Measure calculation time and verify sub-second performance
    - _Requirements: 11.3_

- [ ] 15. Implement Strategic Behavior
  - [ ] 15.1 Add adaptive and strategic decision logic
    - Implement adaptive voting strategy based on remaining player count
    - More aggressive with fewer players, more conservative with many
    - Implement vote alignment consideration in suspicion calculation
    - Players who vote together consistently get correlated suspicion adjustments
    - _Requirements: 12.3, 12.4_

  - [ ] 15.2 Write property test for adaptive voting strategy
    - **Property 47: Adaptive voting strategy**
    - **Validates: Requirements 12.3**
    - Test with different player counts and verify strategy adaptation
    - _Requirements: 12.3_

  - [ ] 15.3 Write property test for vote alignment in suspicion
    - **Property 48: Vote alignment in suspicion calculation**
    - **Validates: Requirements 12.4**
    - Set up vote patterns and verify suspicion correlation
    - _Requirements: 12.4_

- [ ] 16. Integrate all components into main agent
  - [ ] 16.1 Create `AmongUsAgent` main class
    - Initialize all components (Parser, GameState, Memory, Contradiction, Suspicion, Decision, TextGen, Stability)
    - Implement `process_turn()` method as main entry point
    - Wire components together in processing pipeline
    - Parse input → Update state → Store claims → Detect contradictions → Update suspicion → Decide action → Generate text
    - Wrap all operations in Stability Layer
    - Add logging for debugging
    - Implement tournament framework interface
    - _Requirements: 10.4, 10.5_

  - [ ] 16.2 Write integration tests for full agent pipeline
    - Test complete pipeline from chat log to response
    - Test agent survives malformed input
    - Test agent handles multiple turns
    - _Requirements: 10.4, 10.5_

- [ ] 17. Final checkpoint - Ensure all tests pass
  - Run all unit tests and verify 100% pass
  - Run all property tests (100 iterations each) and verify 100% pass
  - Verify all 49 correctness properties are tested
  - Ensure test coverage > 90% line coverage, > 85% branch coverage
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 18. Tournament preparation and validation
  - [ ] 18.1 Add tournament-specific features
    - Verify single-file constraint (all code in `among_us_agent.py`)
    - Verify only standard library dependencies used
    - Add command-line interface for tournament framework
    - Add configuration options (time limits, memory limits)
    - Add comprehensive error logging
    - _Requirements: 10.1, 10.3, 10.4, 10.5_

  - [ ] 18.2 Run stress tests
    - Test with large inputs (100+ players, 1000+ claims)
    - Test with long simulations (100+ rounds)
    - Test with rapid-fire inputs (minimal time between turns)
    - Verify no crashes, memory leaks, or timeouts
    - _Requirements: 9.6, 11.1_

  - [ ] 18.3 Run extended property tests
    - Run all property tests with 1000 iterations each
    - Verify 100% pass rate
    - _Requirements: All requirements_

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Checkpoints ensure incremental validation at reasonable breaks
- Property tests validate universal correctness properties with 100+ iterations each
- Unit tests validate specific examples, edge cases, and integration points
- The implementation is a single Python file with modular classes
- All components are wrapped by the Stability Layer for crash-free operation
- The agent uses rule-based reasoning (not RL) for predictable tournament behavior
