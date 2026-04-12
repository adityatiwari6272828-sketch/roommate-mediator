# Roommate Conflict Mediator with Hindsight

An AI-powered conflict mediator for roommates that uses persistent memory via Hindsight by Vectorize to learn patterns, retain dispute history, and provide data-driven mediation recommendations.

## Features

✨ **Smart Memory Management**

- Retains all conflict incidents with temporal context
- Consolidates observations like "Person A's frustration peaks on Monday mornings"
- Tracks correlation patterns (work schedule changes → conflict escalation)

🔍 **Pattern Detection**

- Identifies root causes beyond surface complaints
- Learns second-order patterns (e.g., Person B sabotages after Person A gets promoted)
- Detects temporal patterns (conflicts spike at specific days/times)

🤝 **Mediation Recommendations**

- Evidence-based suggestions backed by historical data
- Contextual understanding of each roommate's personality
- Diplomatic framing considering disposition traits

📊 **Analytics & Insights**

- Conflict frequency trends
- Most common dispute topics
- Success rate of previous resolutions
- Hidden triggers and correlations

## Project Structure

```
roommate-mediator/
├── src/
│   ├── __init__.py
│   ├── mediator.py              # Main mediator agent
│   ├── hindsight_manager.py     # Hindsight API wrapper
│   ├── conflict_analyzer.py     # Pattern analysis engine
│   ├── models.py                # Data models
│   ├── recommendations.py       # Mediation recommendations
│   └── cli.py                   # Command-line interface
├── data/
│   ├── sample_conflicts.json    # Sample data
│   └── house_config.json        # Household configuration
├── tests/
│   └── test_mediator.py         # Test suite
├── .env.example                 # Environment configuration template
├── requirements.txt             # Python dependencies
├── setup.py                     # Project setup
└── README.md                    # This file
```

## Installation

### Prerequisites

- Python 3.10+
- (Optional) Hindsight Cloud account for persistent memory

### Setup

**Works immediately with mock Hindsight - no API key needed!**

1. Clone and install dependencies:

```bash
cd roommate-mediator
pip install -r requirements.txt
```

2. Start using immediately:

```bash
python example_usage.py        # Run demo
python -m src.cli log ...      # Or use CLI
```

3. (Optional) Set up Hindsight Cloud for production:

Go to https://ui.hindsight.vectorize.io/signup to create an account.

Then configure `.env`:

```bash
cp .env.example .env
HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
HINDSIGHT_API_KEY=your_cloud_api_key
```

**For Docker deployment or local Hindsight server, see [DEPLOYMENT.md](DEPLOYMENT.md)**

## Usage

### Basic Usage

```python
from src.mediator import RoommateMediator

# Initialize mediator
mediator = RoommateMediator(household_id="apt_123")

# Log a conflict
mediator.log_conflict(
    person_a="Alice",
    person_b="Bob",
    topic="dishes",
    severity="medium",
    description="Dirty dishes left in sink again",
    context="Bob just got home from work, seems stressed"
)

# Get mediation recommendations
recommendations = mediator.get_recommendations(person_a="Alice", person_b="Bob")
print(recommendations)

# Get insights
insights = mediator.get_insights()
print(insights)
```

### CLI Commands

```bash
# Log a new conflict
python -m src.cli log-conflict

# Get mediation advice
python -m src.cli get-advice --person-a Alice --person-b Bob

# View conflict history
python -m src.cli view-history

# Get household insights
python -m src.cli insights

# Search patterns
python -m src.cli search-pattern "kitchen conflicts"
```

## How It Works

### 1. **Retain** - Memory Storage

When a conflict occurs, the mediator stores:

- **World Facts**: "Alice complained about dishes on June 15 at 7 PM"
- **Experience Facts**: "Mediation recommended chore schedule; Alice accepted"
- **Temporal Context**: Day of week, time, work stress indicators
- **Relationship Context**: Links to Alice's work schedule, Bob's stress patterns

### 2. **Recall** - Multi-Strategy Retrieval

Uses Hindsight's TEMPR (Temporal, Semantic, Keyword, Graph, Relational):

- **Temporal**: "When did Bob get stressed about chores?"
- **Semantic**: "What's similar to this cleaning dispute?"
- **Graph**: "Which related facts correlate with dish conflicts?"
- **Keyword**: "All 'dishes' related incidents"

### 3. **Reflect** - Mediation Reasoning

Hindsight reflects with configured personality:

- **Mission**: "I am a mediator focused on root cause resolution"
- **Directives**: "Never take sides, prioritize fairness"
- **Disposition**: "Empathetic (4/5), analytical (5/5), diplomatic (5/5)"

The system consolidates observations automatically:

- "Alice becomes frustrated → correlation with Bob's low mood"
- "Bob's work stress predicts conflict 80% of the time"
- "Monday mornings have 3x more conflicts than Friday evenings"

## Memory Structure

### Mental Models

```python
{
    "conflict_resolution_strategy": "Data-driven mediation prioritizing root causes",
    "alice_needs": "Predictability and shared responsibility",
    "bob_triggers": "Feeling blamed without context"
}
```

### Observations (Auto-Consolidated)

- "Alice's frustration isn't about dishes—correlates with Bob's Monday morning moodiness"
- "Conflicts decline 60% when preventive chore chart is used"
- "Bob responds better to solutions framed as 'team challenges' vs 'your problem'"

### World Facts

Individual conflict incidents, work schedules, mood indicators, resolution outcomes

## Example Scenario

```
Day 1: Alice logs complaint about dishes
Day 2: Bob logs complaint about noise
Day 3: Mediator retains both, notices temporal proximity

After 2 weeks of data:
Mediator consolidates: "Both conflicts spike on Mondays.
Bob's work stress meetings are Mondays. Alice stays up late Sundays
worried about shared space. ROOT CAUSE: Monday anxiety, not actual
behavior problems."

Recommendation: "Bob, take Monday evening decompress time. Alice,
have Sunday planning session instead of worry time."

Result: Conflicts drop 70%.
```

## API Methods

### Mediator Class

#### `log_conflict(person_a, person_b, topic, severity, description, context)`

Store a new conflict in memory.

#### `get_recommendations(person_a, person_b, include_history=True)`

Get mediation recommendations based on history and patterns.

#### `get_insights()`

Get household-wide conflict insights and trends.

#### `search_pattern(query)`

Search for patterns matching a query.

#### `resolve_conflict(person_a, person_b, resolution)`

Mark a conflict as resolved and store resolution outcome.

#### `get_relationship_score(person_a, person_b)`

Get health score for a roommate pair (0-100).

## Data Models

### Conflict

```python
{
    "id": "conflict_001",
    "person_a": "Alice",
    "person_b": "Bob",
    "topic": "dishes",
    "severity": "medium" | "low" | "high",
    "timestamp": "2024-06-15T19:30:00Z",
    "description": "...",
    "context": "...",
    "resolved": false
}
```

### Insight

```python
{
    "pattern": "Monday morning conflicts",
    "frequency": "80%",
    "root_cause": "Bob's work stress + Alice's anxiety",
    "confidence": 0.85,
    "recommendation": "..."
}
```

## Advanced Features

### Custom Dispositions

Configure mediator personality:

```python
mediator = RoommateMediator(
    disposition={
        "empathy": 4,
        "skepticism": 3,
        "assertiveness": 5
    }
)
```

### Pattern Triggers

Set up automated alerts:

```python
mediator.set_pattern_trigger(
    pattern="conflicts spike",
    threshold_per_week=3,
    action="send_prevention_tips"
)
```

### Relationship Timeline

Visualize relationship health:

```python
timeline = mediator.get_relationship_timeline(person_a="Alice", person_b="Bob")
# Shows conflict frequency, resolution rate, trend
```

## Integration with Hindsight

This project demonstrates:

- ✅ Multi-type memory (facts, observations, mental models)
- ✅ Temporal reasoning (Monday patterns, schedule correlation)
- ✅ Graph relationships (Alice-Bob-shared space dynamics)
- ✅ Automatic observation consolidation
- ✅ Mission/Directive-driven reasoning
- ✅ Multi-strategy retrieval for complex queries

## Future Enhancements

- 📱 Mobile app for real-time conflict logging
- 🤖 Proactive conflict prevention suggestions
- 👥 Multi-household analytics
- 🎯 Machine learning for prediction accuracy
- 📊 Mediation success rate improvement tracking
- 🌐 Integration with smart home for context (noise, temperature)

## License

MIT

## Support

For issues, questions, or suggestions, open an issue on GitHub or check Hindsight docs at https://hindsight.vectorize.io/
