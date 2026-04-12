# Real Hindsight API Integration Guide

## ✅ You Now Have REAL Hindsight API Integration!

The `hindsight_manager.py` has been updated to use **actual Hindsight API calls** instead of mock implementations.

---

## Step-by-Step Setup

### Step 1: Sign Up for Hindsight Cloud

1. Go to: **https://ui.hindsight.vectorize.io/signup**
2. Create your account
3. Create a new memory bank
4. Copy your **API Key** and **Tenant ID**

### Step 2: Update `.env` File

Edit or create `.env`:

```bash
# .env
HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
HINDSIGHT_API_KEY=your_actual_api_key_here
HINDSIGHT_TENANT_ID=your_tenant_id_here
```

**Find your credentials at**: https://ui.hindsight.vectorize.io/settings

### Step 3: Install Required Dependencies

```bash
pip install requests hindsight-sdk
```

Or update requirements:

```bash
pip install -r requirements.txt
```

The updated `requirements.txt` includes `requests` for HTTP calls.

### Step 4: Verify Configuration

```bash
cd c:\Users\vijay\Desktop\Elseworks\QuickHustle\better\6\roommate-mediator

# Check your .env is correct
type .env

# Verify you can import
python -c "from src.hindsight_manager import HindsightManager; print('✅ Imports OK')"
```

### Step 5: Run with Real Hindsight

```bash
python example_usage.py
```

You should see output like:

```
✅ [Hindsight API] Memory bank configured: household_apartment_123
✅ [Hindsight API] Conflict retained: dishes (conflict_1234567890.123)
✅ [Hindsight API] Recalled 5 conflicts for 'Alice and Bob'
✅ [Hindsight API] Reflected on mediation for Alice and Bob
✅ [Hindsight API] Retrieved memory statistics
```

---

## What Changed: Real API Endpoints

All these methods now make **real HTTP requests** to Hindsight Cloud:

| Method                       | Endpoint                                | What it does                          |
| ---------------------------- | --------------------------------------- | ------------------------------------- |
| `retain_conflict()`          | `POST /memory_banks/{id}/retain`        | Store conflict in Hindsight           |
| `retain_resolution()`        | `POST /memory_banks/{id}/retain`        | Store resolution outcome              |
| `recall_conflicts()`         | `POST /memory_banks/{id}/recall`        | Search conflicts with TEMPR           |
| `recall_patterns()`          | `POST /memory_banks/{id}/recall`        | Get consolidated observations         |
| `reflect_recommendation()`   | `POST /memory_banks/{id}/reflect`       | Agentic reasoning for recommendations |
| `consolidate_observations()` | `POST /memory_banks/{id}/consolidate`   | Trigger pattern consolidation         |
| `create_mental_model()`      | `POST /memory_banks/{id}/mental_models` | Create domain knowledge               |
| `get_relationship_context()` | `POST /memory_banks/{id}/context`       | Get full pair context                 |
| `search_temporal_pattern()`  | `POST /memory_banks/{id}/search`        | Temporal query                        |
| `get_stats()`                | `GET /memory_banks/{id}/stats`          | Memory bank stats                     |

---

## Example Code

### Basic Usage

```python
from src.mediator import RoommateMediator

# Initialize (uses REAL Hindsight)
mediator = RoommateMediator("apartment_123", ["Alice", "Bob"])

# Log conflict → stored in Hindsight Cloud
mediator.log_conflict(
    person_a="Alice",
    person_b="Bob",
    topic="dishes",
    severity="medium",
    description="Dirty sink again",
    context="Bob working late, stressed"
)

# Get recommendations → uses Hindsight REFLECT
recommendation = mediator.get_recommendations("Alice", "Bob")
mediator.see_recommendation(recommendation)

# Get insights → queries Hindsight
insights = mediator.get_insights()
mediator.see_insights(insights)
```

### Expected Output

```
✅ [Hindsight API] Memory bank configured: household_apartment_123
✅ [Hindsight API] Conflict retained: dishes (conflict_1714520400.123)
✅ [Hindsight API] Reflected on mediation for Alice and Bob
✅ [Hindsight API] Retrieved memory statistics
```

---

##Troubleshooting

### Problem: "Connection refused"

**Solution**: Check your `.env` file

```bash
# Verify .env has correct URL
cat .env | grep HINDSIGHT_API_URL

# Should show:
# HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
```

### Problem: "Unauthorized" (401)

**Solution**: Check your API key

```bash
# Make sure your API key is correct in .env
cat .env | grep HINDSIGHT_API_KEY

# Get a new key from:
# https://ui.hindsight.vectorize.io/settings
```

### Problem: "Memory bank not found"

**Solution**: The memory bank doesn't exist in your account

1. Go to https://ui.hindsight.vectorize.io/settings
2. Create a new memory bank
3. Copy the correct memory bank ID
4. Or change `household_id` in your code

### Problem: Requests timeout

**Solution**: Hindsight might be slow. Increase timeout:

Edit `src/hindsight_manager.py`:

```python
# Change timeout from 10 to 30 seconds
response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=30  # ← Increase this
)
```

### Problem: "Module 'requests' not found"

**Solution**: Install requests

```bash
pip install requests hindsight-sdk
```

---

## Features Now Working with Real Hindsight

✅ **Retain**: Conflicts stored persistently in Hindsight Cloud
✅ **Recall**: Multi-strategy search (TEMPR) from real memory
✅ **Reflect**: Agentic reasoning with real Hindsight
✅ **Observations**: Auto-consolidated patterns from Hindsight
✅ **Mental Models**: Create domain knowledge in Hindsight
✅ **Statistics**: Real memory bank stats

✅ **Persistent Learning**: Data survives app restarts
✅ **Cross-Session**: Learn from all historical conflicts
✅ **Advanced Search**: Temporal, semantic, keyword, graph search
✅ **Personality-Based Mediation**: Recommendations shaped by mission/directives

---

## Monitoring Real Hindsight Usage

### View Memory Bank Stats

```python
stats = mediator.get_memory_summary()
print(stats)

# Output:
# {
#   "memory_bank_id": "household_apartment_123",
#   "total_conflicts": 15,
#   "total_resolutions": 12,
#   "total_observations": 8,
#   "memory_size_bytes": 45230
# }
```

### Check Hindsight Dashboard

1. Go to: https://ui.hindsight.vectorize.io/memory-banks
2. Select your memory bank
3. See all stored conflicts, observations, and patterns

### Monitor API Calls

Check the `[Hindsight API]` log messages:

```bash
✅ [Hindsight API] Conflict retained: ...
✅ [Hindsight API] Recalled X conflicts for '...'
✅ [Hindsight API] Reflected on mediation for ...
❌ [Hindsight API] Error: ...
```

---

## Advanced: Custom API Configuration

### Use Local Hindsight Server

If you're running Hindsight locally (Docker):

```bash
# .env
HINDSIGHT_API_URL=http://localhost:8000
HINDSIGHT_API_KEY=dev_key
```

Then:

```bash
docker-compose up -d hindsight
python example_usage.py
```

### Use Different Memory Bank

Change the household ID:

```python
# Uses different memory bank
mediator = RoommateMediator("apartment_456", ["Charlie", "Diana"])
```

### Custom Headers/Authentication

Edit `hindsight_manager.py` to add custom headers:

```python
headers = {
    "Authorization": f"Bearer {self.api_key}",
    "Content-Type": "application/json",
    "X-Tenant-ID": self.tenant_id,  # If needed
    "X-Custom-Header": "value"
}
```

---

## Next Steps

1. **Test the integration**: `python example_usage.py`
2. **View your memory bank**: https://ui.hindsight.vectorize.io/memory-banks
3. **Log real conflicts**: Use the meditation system with actual data
4. **Watch patterns emerge**: After 10+ conflicts, see insights form
5. **Deploy to production**: Follow DEPLOYMENT.md

---

## Performance Tips

- **Batch operations**: Log multiple conflicts, then query once
- **Cache results**: Store frequently-used queries
- **Optimize time ranges**: Use temporal search with specific ranges
- **Monitor API quota**: Check Hindsight Cloud dashboard

---

## Support

- **Hindsight Docs**: https://hindsight.vectorize.io/
- **API Reference**: https://api.hindsight.vectorize.io/docs
- **Community**: https://join.slack.com/t/hindsight-space/...

---

## Summary

🎉 **You now have a complete AI agent that:**

✅ Uses REAL Hindsight API for persistent memory
✅ Learns from conflict history across sessions
✅ Automatically consolidates patterns
✅ Reasons with configured personality
✅ Provides intelligent, evidence-based mediation
✅ Survives app restarts with full memory intact

**Start with**: `python example_usage.py`

Your data is now safely stored in **Hindsight Cloud**! 🚀
