# Roommate Conflict Mediator - Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                      ROOMMATE MEDIATOR                          │
│                    (Main Agent Interface)                       │
│  - Coordinates all components                                  │
│  - Exposes high-level API                                      │
│  - Manages household state                                     │
└────────────┬───────────┬────────────┬────────────┬─────────────┘
             │           │            │            │
      ┌──────▼──┐  ┌─────▼────┐  ┌───▼────┐  ┌────▼──────┐
      │ Conflict│  │Hindsight  │  │Pattern  │  │Recomm.   │
      │Analyzer │  │Manager    │  │AnalyzerEngine       │
      └─────┬──┘  └─────┬────┘  └───┬────┘  └────┬──────┘
            │          │             │            │
            └──────────┼─────────────┼────────────┘
                       │             │
         ┌─────────────▼─────────────▼──────────┐
         │                                      │
         │    HINDSIGHT MEMORY SYSTEM           │
         │    (External Vectorize.io Service)   │
         │                                      │
         │  ┌────────────────────────────────┐  │
         │  │ Memory Bank Configuration      │  │
         │  │ - Mission: Fair Mediator       │  │
         │  │ - Directives: Evidence-based   │  │
         │  │ - Disposition: Empathetic      │  │
         │  └────────────────────────────────┘  │
         │                                      │
         │  ┌────────────────────────────────┐  │
         │  │ Retain: Store Facts            │  │
         │  │ - World facts                  │  │
         │  │ - Experience facts             │  │
         │  │ - Temporal context             │  │
         │  │ - Relationship links           │  │
         │  └────────────────────────────────┘  │
         │                                      │
         │  ┌────────────────────────────────┐  │
         │  │ Recall: Multi-Strategy Search  │  │
         │  │ TEMPR (4 strategies parallel)  │  │
         │  │ - Temporal Strategy            │  │
         │  │ - Semantic Strategy            │  │
         │  │ - Keyword Strategy (BM25)      │  │
         │  │ - Graph/Relation Strategy      │  │
         │  │ + RRF Fusion + Cross-Encoder   │  │
         │  └────────────────────────────────┘  │
         │                                      │
         │  ┌────────────────────────────────┐  │
         │  │ Reflect: Agentic Reasoning     │  │
         │  │ Uses mission/directives/mood   │  │
         │  │ Generates recommendations      │  │
         │  └────────────────────────────────┘  │
         │                                      │
         │  ┌────────────────────────────────┐  │
         │  │ Observations (Auto-Consol.)    │  │
         │  │ Synthesized facts from data    │  │
         │  │ Patterns with evidence         │  │
         │  │ Captured behavioral trends     │  │
         │  └────────────────────────────────┘  │
         │                                      │
         └──────────────────────────────────────┘
```

## Component Architecture

### 1. **RoommateMediator** (Main Agent)

**File**: `src/mediator.py`

**Responsibilities**:

- Primary interface for all operations
- Orchestrates other components
- Manages decision flow
- Exposes public API

**Key Methods**:

```python
log_conflict()           # Record a new conflict
resolve_conflict()       # Mark as resolved
get_recommendations()    # Query for advice
get_insights()          # View household analytics
search_patterns()       # Pattern discovery
```

### 2. **HindsightManager** (Memory Adapter)

**File**: `src/hindsight_manager.py`

**Responsibilities**:

- Wraps Hindsight API calls
- Configures memory bank (mission, directives, disposition)
- Implements Retain, Recall, Reflect operations
- Handles API communication

**Key Methods**:

```python
retain_conflict()              # Store via Hindsight
recall_conflicts()             # Multi-strategy search
reflect_recommendation()       # Get agentic reasoning
consolidate_observations()     # Trigger consolidation
```

**Memory Bank Configuration**:

```
Mission: "Fair, empathetic mediator focused on root causes"
Directives:
  - Base recommendations on evidence
  - Never take sides
  - Focus on root causes
  - Consider stress/schedules
  - Prioritize sustainable solutions
Disposition: empathy(4), objectivity(5), skepticism(3), patience(5)
```

### 3. **ConflictAnalyzer** (Analysis Engine)

**File**: `src/conflict_analyzer.py`

**Responsibilities**:

- Local pattern analysis
- Temporal analysis
- Behavioral analysis
- Trigger identification
- Relationship health scoring

**Analysis Types**:

```python
analyze_temporal_patterns()      # "Mondays have 70% conflicts"
analyze_behavioral_patterns()    # "Alice initiates 60%"
analyze_triggers()              # "Dishes mentioned 40%"
analyze_correlations()          # "Stress → conflicts"
```

### 4. **RecommendationEngine** (Reasoning Engine)

**File**: `src/recommendations.py`

**Responsibilities**:

- Generate evidence-based recommendations
- Build reasoning from patterns
- Estimate success probability
- Find similar past cases
- Generate action steps

**Recommendation Generation**:

```
Input: person_a, person_b, conflict_topic
  ↓
Analyze patterns (temporal, behavioral, triggers)
  ↓
Build evidence-based reasoning
  ↓
Generate diplomatic recommendation text
  ↓
Estimate success probability (0.6-0.95)
  ↓
Find similar past cases
  ↓
Generate actionable next steps
  ↓
Output: MediationRecommendation
```

### 5. **Data Models** (Schemas)

**File**: `src/models.py`

**Core Types**:

```python
Conflict                # Individual dispute
Observation            # Consolidated pattern
MediationRecommendation # Advice with reasoning
HouseholdInsight       # Aggregate analytics
RoommateProfile        # Individual info
```

## Data Flow Diagram

### Conflict Logging Flow

```
User logs conflict
    ↓
RoommateMediator.log_conflict()
    ↓
Create Conflict object with timestamp
    ↓
Store in ConflictAnalyzer.conflict_history (local)
    ↓
HindsightManager.retain_conflict()
    ↓
Persist to Hindsight (remote memory bank)
    ↓
Hindsight auto-consolidates related facts into observations
    ↓
✅ Conflict stored and learned from
```

### Recommendation Generation Flow

```
User requests recommendation for Alice & Bob
    ↓
RoommateMediator.get_recommendations()
    ↓
HindsightManager.get_relationship_context()
    ↓
Hindsight RECALLS: all conflicts, patterns, observations
    (Using TEMPR: temporal + semantic + keyword + graph)
    ↓
ConflictAnalyzer analyzes local patterns
    ↓
RecommendationEngine.generate_recommendation()
    ├─ Builds evidence-based reasoning
    ├─ Generates recommendation text
    ├─ Estimates success probability
    └─ Creates next steps
    ↓
HindsightManager.reflect_recommendation()
    ↓
Hindsight REFLECTS using:
    • Mission: Fair mediator
    • Directives: Evidence-based, no side-taking
    • Disposition: Configured personality traits
    ↓
Return MediationRecommendation
    ↓
✅ User receives data-driven advice
```

### Pattern Consolidation Flow (Hindsight)

```
Over time, conflicts are retained...
    ↓
Hindsight periodically consolidates facts into observations:

    Facts:
    - "Conflict on Monday 7 AM"
    - "Conflict on Monday 6:30 AM"
    - "Conflict on Monday 8 AM"
    ↓
    Consolidation:
    → Observation: "70% of conflicts occur on Mondays"

    Facts:
    - "Bob's work meeting on Monday"
    - "Conflict 24 hours after meeting"
    - "No conflict when Bob takes day off"
    ↓
    Consolidation:
    → Observation: "Bob's work stress correlates with conflicts"

✅ Auto-consolidated observations ready for recall
```

## Memory Flow: Retain → Recall → Reflect

### Retain Phase

Conflicts stored with full context:

```
CONFLICT INCIDENT:
  person_a: "Alice"
  person_b: "Bob"
  topic: "dishes"
  severity: "medium"
  timestamp: "2024-06-15T19:30:00Z"
  description: "Dirty dishes left in sink for 3 days"
  context: "Alice frustrated; Bob working late shifts"
  day_of_week: "monday"
  hour_of_day: 19

↓ Stored as WORLD FACT in Hindsight with links to:
  - Related Bob profile facts
  - Work schedule correlations
  - Previous dish conflicts
  - Resolution attempts
```

### Recall Phase (TEMPR)

Multiple search strategies run in parallel:

```
Query: "Issues between Alice and Bob"

1. TEMPORAL: Conflicts ordered by time
   → "Last conflict was 2 days ago"
   → "Peak times: Monday 7-9 PM"

2. SEMANTIC: Conceptual similarity
   → "Kitchen conflicts", "cleanliness issues"
   → "Communication breakdowns"

3. KEYWORD: Exact term matching
   → All "dishes" mentions
   → All "Bob" mentions

4. GRAPH: Relationship navigation
   → Facts connected to Bob
   → Facts about schedules
   → Facts about work stress

↓ RRF (Reciprocal Rank Fusion) combines results
↓ Cross-Encoder reranks for relevance
↓ Returns top results ordered by relevance
```

### Reflect Phase

Reasoning with personality:

```
Context about Alice & Bob + their conflicts
  ↓
Hindsight systems checks in order:
  1. Mental Models (expert knowledge)
  2. Observations (auto-consolidated patterns)
  3. Raw Facts (individual incidents)
  ↓
Applies personality traits:
  - Empathy (4/5): Considers both perspectives
  - Objectivity (5/5): Focuses on data
  - Skepticism (3/5): Healthy questioning
  - Patience (5/5): Nuanced approach
  ↓
Applies directives:
  ✓ "Never take sides" → balanced recommendation
  ✓ "Root cause focus" → investigates why
  ✓ "Evidence-based" → cites patterns
  ↓
Generates recommendation considering mission:
  "I am a fair mediator focused on sustainable solutions"
  ↓
Output: Nuanced, fair, evidence-backed recommendation
```

## Hindsight Integration Points

### 1. Memory Bank Initialization

```python
{
  "mission": "Fair, empathetic mediation...",
  "directives": [...],
  "disposition": {"empathy": 4, "objectivity": 5, ...}
}
```

### 2. Retention

```python
hindsight.retain_conflict(conflict_facts)
hindsight.retain_resolution(conflict_id, resolution)
hindsight.create_mental_model(title, description, applies_to)
```

### 3. Retrieval

```python
hindsight.recall_conflicts(query, person_a, person_b)
hindsight.recall_patterns(pattern_type)
hindsight.search_temporal_pattern(query, time_range)
```

### 4. Reasoning

```python
hindsight.reflect_recommendation(context)
hindsight.consolidate_observations(person_a, person_b)
```

## Local Analysis vs Remote Memory

### Local (ConflictAnalyzer)

- Works on in-memory conflict_history
- Fast, immediate analysis
- Doesn't persist between sessions
- Good for real-time pattern detection

### Remote (Hindsight)

- Persistent storage
- Cross-session learning
- Auto-consolidation
- Advanced reasoning with personality
- Survives app restarts

## Extensibility Points

### Add Custom Patterns

```python
# In ConflictAnalyzer:
def analyze_custom_pattern(self):
    """Your custom analysis"""
```

### Add Custom Recommendations

```python
# In RecommendationEngine:
def generate_custom_recommendation(self):
    """Your custom logic"""
```

### Add Custom Dispositions

```python
# In HindsightManager:
disposition = {
    "empathy": 3,
    "skepticism": 4,
    # Custom traits...
}
```

## Performance Considerations

### Scalability

- **Local Analysis**: O(n) where n = number of conflicts (in-memory)
- **Remote Analysis**: Hindsight scales to millions of facts
- **Recommendation Time**: ~100-500ms (API roundtrip dependent)

### Memory Usage

- Hindsight handles persistent storage
- Local conflict_history grows with incidents
- TEMPR search is parallelized

### Optimization

- Batch conflict logging for high-frequency scenarios
- Use pattern triggers for automated alerts
- Archive old conflicts to Hindsight

## Testing Strategy

```python
# See tests/ for:
- Unit tests for analyzers
- Integration tests with mock Hindsight
- Example scenarios
```

## Deployment Options

### Development

```bash
python example_usage.py
```

### Docker (with Hindsight server)

```bash
docker-compose up
```

### Cloud (Hindsight Cloud)

```bash
# Use hindsight Cloud credentials in .env
# No local server needed
```

## Future Enhancements

1. **Predictive Analytics**: Forecast conflict probability
2. **Multi-household**: Analytics across multiple homes
3. **Audio Analysis**: Sentiment from recordings
4. **Smart Home Integration**: Temperature, noise sensors
5. **Proactive Alerts**: "Conflict likely in 24 hours"
6. **Mobile App**: Easy conflict logging
7. **Analytics Dashboard**: Visual insights
8. **Custom Mediators**: Train on household norms

---

This architecture demonstrates how a modern AI agent uses persistent, contextual memory (Hindsight) to reason about complex human dynamics and provide sustainable, evidence-based guidance.
