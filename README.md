# Agentic Among Us Bot

An autonomous AI agent for the "Agentic Among Us" hackathon by Tryst ARIES-IITD and Eightfold.ai.

## Quick Start

```bash
# Install dependencies
pip install hypothesis pytest

# Run tests
python -m pytest test_among_us_agent.py -v

# See examples
python example_usage.py

# Run agent
python among_us_agent.py
```

## Usage

```python
from among_us_agent import AmongUsAgent

# Create agent
agent = AmongUsAgent()
agent.gamestate.agent_role = "crewmate"  # or "impostor"

# Process turn
response = agent.process_turn(chat_log)
```

## Files

- **among_us_agent.py** - Main agent (submit this to tournament)
- **test_among_us_agent.py** - Test suite (18 tests passing)
- **example_usage.py** - Usage examples
- **HOW_TO_USE.md** - Complete usage guide
- **.kiro/specs/** - Requirements, design, and task list

## Status

✅ Foundation complete (all 8 components scaffolded)
✅ Stability layer working (no crashes)
✅ 18 tests passing
🔄 Needs implementation of component logic (follow `.kiro/specs/agentic-among-us-bot/tasks.md`)

## Architecture

```
Chat Log → Parser → GameState → Memory → Contradictions → 
Suspicion → Decision → TextGen → Response
```

All wrapped by StabilityLayer for crash-free operation.

## Documentation

See **HOW_TO_USE.md** for complete usage guide.

## License

MIT
