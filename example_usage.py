"""
Example usage of the Agentic Among Us Bot

This script demonstrates how to use the agent in different scenarios.
"""

from among_us_agent import AmongUsAgent


def example_1_basic_usage():
    """Basic agent initialization and single turn."""
    print("=" * 60)
    print("Example 1: Basic Usage")
    print("=" * 60)
    
    # Create agent
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    
    # Process a turn
    chat_log = "Alice: I was in Cafeteria doing wiring task"
    response = agent.process_turn(chat_log)
    
    print(f"Chat Log: {chat_log}")
    print(f"Agent Response: {response}")
    print()


def example_2_contradiction_detection():
    """Demonstrate contradiction detection."""
    print("=" * 60)
    print("Example 2: Contradiction Detection")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    agent.gamestate.alive_players = {"Alice", "Bob", "Agent"}
    
    # Turn 1: Alice claims location
    chat_log_1 = "Alice: I was in Cafeteria at timestamp 100"
    response_1 = agent.process_turn(chat_log_1)
    print(f"Turn 1: {chat_log_1}")
    print(f"Agent: {response_1}\n")
    
    # Turn 2: Bob contradicts Alice
    chat_log_2 = "Bob: I saw Alice in Medbay at timestamp 100"
    response_2 = agent.process_turn(chat_log_2)
    print(f"Turn 2: {chat_log_2}")
    print(f"Agent: {response_2}\n")
    
    # Check contradictions
    contradictions = agent.contradiction_engine.detect_all_contradictions()
    print(f"Contradictions detected: {len(contradictions)}")
    
    # Check suspicion scores
    print("\nSuspicion Scores:")
    for player in agent.gamestate.alive_players:
        if player != "Agent":
            score = agent.suspicion.get_suspicion_score(player)
            print(f"  {player}: {score:.2f}")
    print()


def example_3_impostor_mode():
    """Demonstrate impostor behavior."""
    print("=" * 60)
    print("Example 3: Impostor Mode")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "impostor"
    agent.gamestate.alive_players = {"Alice", "Bob", "Charlie", "Agent"}
    
    # Meeting called - need alibi
    chat_log = "Meeting called. Everyone report your locations."
    response = agent.process_turn(chat_log)
    
    print(f"Chat Log: {chat_log}")
    print(f"Impostor Agent: {response}")
    print()


def example_4_voting_scenario():
    """Demonstrate voting logic."""
    print("=" * 60)
    print("Example 4: Voting Scenario")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    agent.gamestate.alive_players = {"Alice", "Bob", "Charlie", "Agent"}
    
    # Build up suspicion
    agent.suspicion.suspicion_scores["Alice"] = 85.0
    agent.suspicion.suspicion_scores["Bob"] = 30.0
    agent.suspicion.suspicion_scores["Charlie"] = 45.0
    
    # Voting time
    chat_log = "Time to vote. Who is the impostor?"
    response = agent.process_turn(chat_log)
    
    print(f"Chat Log: {chat_log}")
    print(f"\nSuspicion Scores:")
    for player in ["Alice", "Bob", "Charlie"]:
        score = agent.suspicion.get_suspicion_score(player)
        print(f"  {player}: {score:.2f}")
    print(f"\nAgent Vote: {response}")
    print()


def example_5_multi_turn_game():
    """Simulate a multi-turn game."""
    print("=" * 60)
    print("Example 5: Multi-Turn Game Simulation")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    agent.gamestate.alive_players = {"Alice", "Bob", "Charlie", "Dave", "Agent"}
    agent.gamestate.round_number = 1
    
    turns = [
        "Round 1 starts. All players alive.",
        "Alice: I'm going to do tasks in Electrical",
        "Bob: I'll be in Medbay",
        "Charlie: Heading to Cafeteria",
        "Dave was found dead in Electrical!",
        "Meeting called!",
        "Alice: I was in Cafeteria when the kill happened",
        "Bob: Wait, Alice said she was going to Electrical earlier",
        "Charlie: I can confirm I saw Alice in Cafeteria",
        "Time to vote!"
    ]
    
    for i, chat_log in enumerate(turns, 1):
        print(f"\nTurn {i}: {chat_log}")
        response = agent.process_turn(chat_log)
        print(f"Agent: {response}")
        
        # Update game state for death
        if "Dave was found dead" in chat_log:
            agent.gamestate.mark_player_dead("Dave")
    
    print("\n" + "=" * 60)
    print("Game State Summary:")
    print(f"Alive: {agent.gamestate.alive_players}")
    print(f"Dead: {agent.gamestate.dead_players}")
    print(f"Total claims stored: {len(agent.memory.all_claims)}")
    print()


def example_6_stress_test():
    """Test agent stability with edge cases."""
    print("=" * 60)
    print("Example 6: Stress Test (Edge Cases)")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    
    edge_cases = [
        "",  # Empty input
        "###",  # Garbage input
        "A" * 10000,  # Very long input
        None,  # This will be converted to string
        "Player1: " + "x" * 1000,  # Long message
    ]
    
    for i, test_input in enumerate(edge_cases, 1):
        try:
            # Convert None to empty string
            if test_input is None:
                test_input = ""
            
            response = agent.process_turn(str(test_input))
            status = "✅ PASSED"
        except Exception as e:
            response = f"ERROR: {e}"
            status = "❌ FAILED"
        
        print(f"Test {i}: {status}")
        if len(str(test_input)) > 50:
            print(f"  Input: {str(test_input)[:50]}... (truncated)")
        else:
            print(f"  Input: {test_input}")
        print(f"  Response: {response[:100]}")
        print()


def example_7_inspect_agent_state():
    """Show how to inspect agent's internal state."""
    print("=" * 60)
    print("Example 7: Inspecting Agent State")
    print("=" * 60)
    
    agent = AmongUsAgent()
    agent.gamestate.agent_role = "crewmate"
    agent.gamestate.alive_players = {"Alice", "Bob", "Agent"}
    
    # Process some turns
    agent.process_turn("Alice: I was in Cafeteria")
    agent.process_turn("Bob: I was in Medbay")
    agent.process_turn("Alice: Actually, I was in Electrical")
    
    # Inspect state
    print("Game State:")
    print(f"  Role: {agent.gamestate.agent_role}")
    print(f"  Round: {agent.gamestate.round_number}")
    print(f"  Alive: {agent.gamestate.alive_players}")
    print(f"  Dead: {agent.gamestate.dead_players}")
    
    print("\nMemory System:")
    print(f"  Total claims: {len(agent.memory.all_claims)}")
    for player in ["Alice", "Bob"]:
        claims = agent.memory.get_player_claims(player)
        print(f"  {player}: {len(claims)} claims")
    
    print("\nSuspicion Scores:")
    for player in ["Alice", "Bob"]:
        score = agent.suspicion.get_suspicion_score(player)
        print(f"  {player}: {score:.2f}")
    
    print("\nContradictions:")
    contradictions = agent.contradiction_engine.detect_all_contradictions()
    print(f"  Detected: {len(contradictions)}")
    
    print()


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("AGENTIC AMONG US BOT - USAGE EXAMPLES")
    print("=" * 60 + "\n")
    
    examples = [
        example_1_basic_usage,
        example_2_contradiction_detection,
        example_3_impostor_mode,
        example_4_voting_scenario,
        example_5_multi_turn_game,
        example_6_stress_test,
        example_7_inspect_agent_state,
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"❌ Example failed with error: {e}\n")
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
