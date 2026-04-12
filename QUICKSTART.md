# Roommate Conflict Mediator - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### ⚠️ Important: No Additional Setup Required!

This project works **out-of-the-box** with mock Hindsight for development and testing.

- No API keys needed to get started
- No external services required
- Demo runs immediately after installation

To use with a real **Hindsight Cloud** deployment (production), see the [Production Setup](#production-setup) section below.

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment (Optional)

```bash
cp .env.example .env
# Edit .env only if you're using Hindsight Cloud
```

### Step 3: Run the Demo

```bash
python example_usage.py
```

This will run a complete scenario showing:

- ✅ Conflict logging and retention
- ✅ Pattern detection and consolidation
- ✅ Mediation recommendations
- ✅ Household insights

## 📝 Common Tasks

### Log a Conflict

**Option 1: Using Python**

```python
from src.mediator import RoommateMediator

mediator = RoommateMediator("apt_123", ["Alice", "Bob"])

mediator.log_conflict(
    person_a="Alice",
    person_b="Bob",
    topic="dishes",
    severity="medium",
    description="Dirty dishes left in sink",
    context="Alice woke up to find them"
)
```

**Option 2: Using CLI**

```bash
python -m src.cli log \
  --person-a Alice \
  --person-b Bob \
  --topic dishes \
  --severity medium \
  --description "Dirty dishes left in sink" \
  --context "Alice woke up to find them"
```

### Get Mediation Recommendations

```python
recommendation = mediator.get_recommendations(
    person_a="Alice",
    person_b="Bob"
)
mediator.see_recommendation(recommendation)
```

Or via CLI:

```bash
python -m src.cli recommend \
  --person-a Alice \
  --person-b Bob
```

### View Household Insights

```python
insights = mediator.get_insights()
mediator.see_insights(insights)
```

Or via CLI:

```bash
python -m src.cli insights
```

### View Conflict Timeline

```python
mediator.print_dispute_timeline()
```

Or via CLI:

```bash
python -m src.cli history
```

### Mark Conflict as Resolved

```python
mediator.resolve_conflict(
    conflict_id="conflict_123456",
    person_a="Alice",
    person_b="Bob",
    resolution_notes="Created chore chart; Bob and Alice agreed on schedule"
)
```

## 🔗 Understanding Hindsight Integration

### The 3 Pillars: Retain, Recall, Reflect

#### 1. **Retain** (Memory Storage)

Conflicts are stored with rich context:

```python
- World Facts: "Alice complained about dishes on Monday 7 PM"
- Temporal Context: Day of week, time of day, work schedule
- Relationship Context: Links to Bob's stress patterns
- Resolution History: What worked before
```

#### 2. **Recall** (Multi-Strategy Retrieval)

Hindsight uses TEMPR (4 strategies running in parallel):

```
- Temporal: "When do conflicts spike?"
- Semantic: "What's conceptually similar?"
- Keyword: "Find all 'dish' incidents"
- Graph: "Who does this involve? What correlates?"
```

#### 3. **Reflect** (Reasoning)

Uses configured personality to generate recommendations:

```
Mission: "Fair, empathetic mediator"
Directives: "Never take sides", "Root cause focus"
Disposition: "Empathetic, objective, patient"
```

### Memory Types Demonstrated

| Type              | Example                                            |
| ----------------- | -------------------------------------------------- |
| **World Facts**   | "Bob worked late shift Tuesday"                    |
| **Observations**  | "Bob's work stress predicts conflicts 80%"         |
| **Mental Models** | "Team dynamic: conflict → discussion → resolution" |

## 📊 Key Insights the System Can Discover

After enough data, the system learns:

- **Temporal**: "70% of conflicts happen on Monday mornings"
- **Behavioral**: "Alice initiates 60% of conflicts"
- **Triggers**: "Dishes are mentioned in 40% of disputes"
- **Correlation**: "Conflicts spike 24 hours after Bob's stressful work meetings"
- **Resolution**: "Average resolution time: 18 hours; 75% success rate"

## 🔄 Workflow Example

```
Day 1: Alice logs complaint about dishes
       ↓
Hindsight RETAINS: fact + temporal context

Day 2: Bob logs complaint about noise
       ↓
Hindsight RETAINS: second fact

Day 3: You ask "Get recommendations"
       ↓
Hindsight RECALLS: both incidents, patterns
       ↓
Hindsight REFLECTS: using mission/directives
       ↓
System returns: "Root cause analysis: Both conflicts
               spike on Mondays. Bob's work stress
               meetings are Mondays. Solution: Monday
               decompression time for Bob"

Week 2: You implement solution
        ↓
Conflicts drop 70%
```

## 🎯 Advanced Usage

### Search Patterns

```python
results = mediator.search_patterns("Monday conflicts")
```

### Get Intervention Strategies

```python
strategies = mediator.get_intervention_strategies(
    person_a="Alice",
    person_b="Bob"
)
```

### Calculate Relationship Health

```python
score = mediator.analyzer.calculate_relationship_health(
    person_a="Alice",
    person_b="Bob"
)
# Returns 0-100 score
```

### View Memory Statistics

```python
stats = mediator.get_memory_summary()
# Shows: total conflicts, resolutions, observations stored
```

## ⚙️ Production Setup: Hindsight Cloud Integration

The default setup works with **mock Hindsight** (in-memory). For production with persistent memory, use **Hindsight Cloud**.

### Step 1: Sign Up for Hindsight Cloud

1. Go to https://ui.hindsight.vectorize.io/signup
2. Create an account
3. Create a memory bank
4. Copy your API key and tenant ID

### Step 2: Install Hindsight SDK (Optional for Cloud)

```bash
# If using Hindsight Cloud
pip install hindsight-sdk
```

### Step 3: Configure

```bash
# .env
HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
HINDSIGHT_API_KEY=your_cloud_api_key_here
HINDSIGHT_TENANT_ID=your_tenant_id
```

### Step 4: Run

```python
from src.mediator import RoommateMediator

# Uses Hindsight Cloud automatically
mediator = RoommateMediator("apartment_123", ["Alice", "Bob"])
```

**Benefits of Cloud**:

- ✅ Persistent memory across restarts
- ✅ Auto-consolidation of patterns
- ✅ No server management
- ✅ Automatic backups

See [DEPLOYMENT.md](DEPLOYMENT.md) for more options (Docker, Docker Compose, local server).

## 🔧 Configuration

Edit `.env` to customize:

```ini
# For Hindsight Cloud (optional)
HINDSIGHT_API_URL=http://localhost:8000
HINDSIGHT_API_KEY=your_key_here

# Household Setup
HOUSEHOLD_ID=apartment_123
ROOMMATES=Alice,Bob

# Mediation Settings
ANALYSIS_DEPTH=detailed
AUTO_DETECT_PATTERNS=true
```

## 📚 Project Structure

```
roommate-mediator/
├── src/
│   ├── mediator.py              # Main agent
│   ├── hindsight_manager.py     # Hindsight API wrapper
│   ├── conflict_analyzer.py     # Pattern analysis
│   ├── recommendations.py       # Mediation logic
│   ├── models.py                # Data structures
│   └── cli.py                   # Command-line interface
├── data/
│   └── house_config.json        # Household config
├── example_usage.py             # Comprehensive demo
├── requirements.txt             # Dependencies
└── README.md                    # Full documentation
```

## ❓ FAQ

**Q: How much conflict history do I need before recommendations are useful?**
A: After 3-5 conflicts, patterns start emerging. With 10+, the system becomes very accurate.

**Q: What if I have more than 2 roommates?**
A: The system tracks pairwise relationships. Add more roommates in the config, and analyze each pair separately.

**Q: Can I export the data?**
A: Yes—Hindsight supports data export. Check `hindsight_manager.get_stats()`.

**Q: How does Hindsight avoid taking sides?**
A: The `Directive` "Never take sides" is enforced. Recommendations focus on system-level changes, not personality judgments.

**Q: Can I use this without the actual Hindsight service?**
A: Yes! This implementation works as a proof-of-concept. For production, you'll need Hindsight Cloud or a local server.

## 🚀 Next Steps

1. **Try the demo**: `python example_usage.py`
2. **Log real conflicts** from your household
3. **Wait for patterns** (5-10 incidents minimum)
4. **Get recommendations** and implement them
5. **Track results** with resolution tracking

## 💡 Tips for Best Results

- Log conflicts **as soon as they happen** (fresh details matter)
- Include **context** (work stress, time of day, etc.)
- **Resolve conflicts** to teach the system what works
- **Review insights weekly** to catch emerging patterns
- **Implement recommendations** and track their effectiveness

## 📞 Support

- See full README.md for detailed documentation
- Check Hindsight docs: https://hindsight.vectorize.io/
- Open issues on GitHub with specific questions

---

**🎉 Ready to transform your household's conflict management?**

Start with: `python example_usage.py`
