# How to Use Your Agent in the Tournament

## 🎯 Simple Answer

The tournament will use your agent like this:

```python
from among_us_agent import AmongUsAgent

# Create agent once
agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"  # or "impostor"

# Call each turn
response = agent.process_turn(chat_log)
```

**You submit:** `among_us_agent.py`

**Tournament calls:** `agent.process_turn(chat_log)` each turn

**Agent returns:** A text response (string)

## 🚀 Try It Now

### 1. Run the Examples
```bash
python example_usage.py
```

This shows 7 different scenarios including:
- Basic usage
- Contradiction detection
- Impostor mode
- Voting
- Multi-turn games
- Stress testing

### 2. Test Manually

Create a file `test_my_agent.py`:

```python
from among_us_agent import AmongUsAgent

# Initialize
agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"
agent.gamestate.alive_players = {"Alice", "Bob", "Charlie", "Agent"}

# Turn 1
print("Turn 1:")
response = agent.process_turn("Alice: I was in Cafeteria")
print(f"Agent says: {response}\n")

# Turn 2
print("Turn 2:")
response = agent.process_turn("Bob: I saw Alice in Medbay")
print(f"Agent says: {response}\n")

# Turn 3 - Vote
print("Turn 3:")
response = agent.process_turn("Time to vote!")
print(f"Agent says: {response}")
```

Run it:
```bash
python test_my_agent.py
```

## 📋 What the Agent Does

### Current Status (Foundation Complete)

✅ **Accepts input:** Any chat log string
✅ **Never crashes:** StabilityLayer catches all errors
✅ **Returns output:** Always returns a string response
✅ **Tracks state:** Remembers players, votes, claims
✅ **Both roles:** Supports Crewmate and Impostor

### What Needs Implementation

The agent currently returns placeholder responses like "Observing as crewmate."

To make it smart, you need to implement:

1. **Chat Parser** - Extract information from chat logs
2. **Contradiction Engine** - Detect lies and conflicts
3. **Decision Engine** - Make strategic decisions
4. **Text Generator** - Generate natural responses

Follow: `.kiro/specs/agentic-among-us-bot/tasks.md`

## 🎮 Tournament Integration

### How Tournament Will Call Your Agent

**Option A: Direct Import (Most Likely)**
```python
# Tournament code
from among_us_agent import AmongUsAgent

agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"

# Each turn
response = agent.process_turn(chat_log)
```

**Option B: Function Interface**
```python
# Tournament code
from tournament_interface import play_turn, initialize_agent

initialize_agent(role="crewmate")
response = play_turn(chat_log)
```

**Option C: Class Interface**
```python
# Tournament code
from tournament_interface import TournamentAgent

agent = TournamentAgent(role="crewmate")
response = agent.process_turn(chat_log)
```

Your implementation supports **all three patterns**.

## 📦 What to Submit

Submit **only** this file:
```
among_us_agent.py
```

This single file contains:
- All data models
- All 8 components
- Main agent class
- Everything needed to run

## 🧪 Testing Before Submission

### 1. Run All Tests
```bash
python -m pytest test_among_us_agent.py -v
```

Should show: `18 passed`

### 2. Run Examples
```bash
python example_usage.py
```

Should complete without errors.

### 3. Test Stability
```python
from among_us_agent import AmongUsAgent

agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"

# Test edge cases
test_cases = ["", "###", "A" * 10000, None]

for test in test_cases:
    try:
        response = agent.process_turn(str(test) if test else "")
        print(f"✅ Handled: {str(test)[:30]}")
    except Exception as e:
        print(f"❌ FAILED: {e}")
```

All should show ✅

### 4. Check Response Time
```python
import time
from among_us_agent import AmongUsAgent

agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"

start = time.time()
response = agent.process_turn("Alice: I was in Cafeteria")
elapsed = time.time() - start

print(f"Response time: {elapsed:.3f}s")
# Should be < 1 second
```

## 🎯 Understanding the Flow

```
Tournament gives you: "Alice: I was in Cafeteria. Bob: I saw Alice in Medbay."
                                    ↓
                        agent.process_turn(chat_log)
                                    ↓
                    [Your agent processes it]
                                    ↓
                        Returns: "I vote for Alice"
                                    ↓
                    Tournament receives response
```

## 🔧 Customizing Agent Behavior

### Set Role
```python
agent.gamestate.agent_role = "crewmate"  # or "impostor"
```

### Set Players
```python
agent.gamestate.alive_players = {"Alice", "Bob", "Charlie", "Agent"}
agent.gamestate.dead_players = {"Dave"}
```

### Adjust Thresholds
```python
# More aggressive accusations (after implementing)
agent.decision_engine.accusation_threshold = 60  # Default: 70

# More memory
agent.memory.max_claims_per_player = 200  # Default: 100
```

## 📊 Monitoring Agent

### Check What Agent Knows
```python
agent = AmongUsAgent()
agent.process_turn("Alice: I was in Cafeteria")

# Inspect state
print(f"Claims: {len(agent.memory.all_claims)}")
print(f"Alive: {agent.gamestate.alive_players}")
print(f"Dead: {agent.gamestate.dead_players}")
print(f"Suspicion: {agent.suspicion.suspicion_scores}")
```

### Debug Output
```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Now agent will print debug info
agent = AmongUsAgent()
agent.process_turn("Alice: I was in Cafeteria")
```

## 🏆 Tournament Day

### Before Tournament
1. ✅ Complete implementation (follow task list)
2. ✅ Run all tests
3. ✅ Test with examples
4. ✅ Check response time < 1 second
5. ✅ Test both Crewmate and Impostor roles
6. ✅ Verify no crashes with bad input

### During Tournament
- Your agent runs automatically
- Tournament calls `process_turn()` each turn
- Your agent returns responses
- Tournament scores based on:
  - **Stability** (no crashes)
  - **Logic** (detecting contradictions)
  - **Consistency** (no self-contradictions)
  - **Win Rate** (surviving/winning games)

### Submission
Upload `among_us_agent.py` to the tournament platform (Unstop).

## 💡 Quick Tips

1. **Start Simple**: Get basic functionality working first
2. **Test Often**: Run tests after each change
3. **Stay Stable**: Never let agent crash (most important!)
4. **Be Fast**: Keep response time under 1 second
5. **Follow Tasks**: Use `.kiro/specs/agentic-among-us-bot/tasks.md` as guide

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `QUICK_START.md` | Quick start guide |
| `USAGE_GUIDE.md` | Detailed usage documentation |
| `TOURNAMENT_REQUIREMENTS.md` | Tournament requirements analysis |
| `RULEBOOK_COMPLIANCE_CHECK.md` | Compliance verification |
| `README.md` | Project overview |
| `HOW_TO_USE.md` | This file |

## 🆘 Common Questions

**Q: How does tournament call my agent?**
A: `agent = AmongUsAgent()` then `agent.process_turn(chat_log)` each turn

**Q: What do I submit?**
A: Only `among_us_agent.py`

**Q: What if my agent crashes?**
A: Immediate elimination! Use StabilityLayer (already implemented)

**Q: How do I test it?**
A: Run `python example_usage.py` or `python -m pytest test_among_us_agent.py -v`

**Q: What's the current status?**
A: Foundation complete, needs implementation of component logic (follow task list)

**Q: How long to complete?**
A: Following the task list: 2-3 days for basic functionality, 1 week for full implementation

## 🚀 Next Steps

1. **Read**: `.kiro/specs/agentic-among-us-bot/tasks.md`
2. **Implement**: Start with Task 2 (Chat Parser)
3. **Test**: Run tests after each task
4. **Iterate**: Complete all 18 tasks
5. **Submit**: Upload `among_us_agent.py`

Good luck in the tournament! 🎮🏆
