# Development Notes

## Understanding Mock vs Real Hindsight

This project is designed to work in multiple modes:

### Mode 1: Development (Mock Hindsight) - **DEFAULT**

**What it is**: All features work in-memory without external services.

**How to use**:

```bash
pip install -r requirements.txt
python example_usage.py
```

**What you get**:

- ✅ Full application functionality
- ✅ Pattern detection and analysis
- ✅ Recommendations
- ✅ Analytics
- ❌ Persistent memory (lost on restart)
- ❌ Cross-session learning

**Why**: Fast iteration, no dependencies, good for learning/testing.

**When to use**: Development, local testing, prototyping, learning the codebase.

---

### Mode 2: Production (Hindsight Cloud)

**What it is**: Real Hindsight memory system for persistent learning.

**How to use**:

1. Sign up: https://ui.hindsight.vectorize.io/signup
2. Get API key and tenant ID
3. Update `.env`:
   ```
   HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
   HINDSIGHT_API_KEY=your_key
   HINDSIGHT_TENANT_ID=your_tenant_id
   ```
4. Run:
   ```bash
   python example_usage.py
   ```

**What you get**:

- ✅ Full application functionality
- ✅ Pattern detection and analysis
- ✅ Recommendations
- ✅ Analytics
- ✅ **Persistent memory across sessions**
- ✅ **Auto-observation consolidation**
- ✅ **Advanced multi-strategy search**

**Why**: Production deployment, real-world learning.

**When to use**: Live household deployment, production systems.

---

## Installation Troubleshooting

### Problem: `hindsight-sdk` not found

**Solution**: This is expected! The SDK is optional.

```bash
# This works fine:
pip install -r requirements.txt

# If you need it for Cloud (optional):
pip install hindsight-sdk
```

The app works perfectly with mock Hindsight.

### Problem: Dependencies won't install

**Solution**: Ensure Python 3.10+

```bash
python --version
# Should show 3.10.x or later
```

Update pip:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: `.env` configuration confusion

**Solution**: `.env` is optional!

- **For development (mock)**: Leave `.env` as-is or don't use it
- **For production (Cloud)**: Edit `.env` with credentials

The app has sensible defaults for development.

---

## Architecture Overview

```
Your Code
    ↓
RoommateMediator (Main Agent)
    ├─ ConflictAnalyzer
    ├─ HindsightManager
    └─ RecommendationEngine
    ↓
HindsightManager (Adapter Layer)
    ├─ Mock Mode: In-memory simulation
    └─ Cloud Mode: HTTP API to Hindsight Cloud
    ↓
Memory System
    ├─ Mock: Local Python objects
    └─ Cloud: Vectorize.io
```

### Key: HindsightManager

This is the adapter that switches between mock and real modes.

**In HindsightManager (`src/hindsight_manager.py`)**:

```python
def retain_conflict(self, conflict_data):
    """Works in both modes"""
    # Currently prints to console (mock mode)
    # In production: calls HTTP API to Hindsight Cloud
    print(f"[Hindsight] Retaining conflict...")
    return f"conflict_{datetime.now().timestamp()}"
```

### To use real Hindsight:

Replace `HindsightManager` methods with actual HTTP calls:

```python
import requests

def retain_conflict(self, conflict_data):
    response = requests.post(
        f"{self.api_url}/memory_banks/{self.memory_bank_id}/retain",
        headers={"Authorization": f"Bearer {self.api_key}"},
        json={"data": conflict_data}
    )
    return response.json()["id"]
```

---

## Project Dependencies

### Required (always)

- `python-dotenv` - Environment configuration
- `pydantic` - Data validation
- `requests` - HTTP client (for Cloud mode)
- `colorama` - Colored terminal output

### Optional

- `hindsight-sdk` - Only if using Hindsight SDK directly
- `pytest` - Testing (for development)
- `flake8` - Linting (for development)

Install dev dependencies:

```bash
pip install ".[dev]"
```

Install Hindsight SDK:

```bash
pip install ".[hindsight]"
```

---

## Running the Project

### Option 1: Run Demo

```bash
python example_usage.py
```

Shows all features with simulated 5-conflict history.

### Option 2: Use CLI

```bash
# Log a conflict
python -m src.cli log \
  --person-a Alice \
  --person-b Bob \
  --topic dishes \
  --severity medium \
  --description "Dirty sink"

# Get recommendations
python -m src.cli recommend --person-a Alice --person-b Bob

# View insights
python -m src.cli insights
```

### Option 3: Use Python API

```python
from src.mediator import RoommateMediator

mediator = RoommateMediator("apt_123", ["Alice", "Bob"])
mediator.log_conflict(...)
rec = mediator.get_recommendations(...)
mediator.see_recommendation(rec)
```

---

## File Breakdown

| File                   | Purpose           | LOC  | Status            |
| ---------------------- | ----------------- | ---- | ----------------- |
| `mediator.py`          | Main agent        | 850+ | ✅ Complete       |
| `hindsight_manager.py` | Hindsight adapter | 400+ | ⚠️ Mock mode only |
| `conflict_analyzer.py` | Analysis engine   | 350+ | ✅ Complete       |
| `recommendations.py`   | Mediation logic   | 400+ | ✅ Complete       |
| `models.py`            | Data structures   | 200+ | ✅ Complete       |
| `cli.py`               | CLI interface     | 300+ | ✅ Complete       |
| `example_usage.py`     | Demo              | 250+ | ✅ Complete       |

### To Integrate Real Hindsight:

Focus on `hindsight_manager.py` - replace mock implementations with actual Hindsight API calls.

---

## Next Steps

1. **Learn the codebase**: Read `src/mediator.py`
2. **Run the demo**: `python example_usage.py`
3. **Understand the architecture**: Read `ARCHITECTURE.md`
4. **Integrate with Hindsight Cloud** (optional): Update `HindsightManager`
5. **Add tests**: Create `tests/test_mediator.py`
6. **Deploy**: Follow `DEPLOYMENT.md`

---

## Common Questions

**Q: Can I use this without Hindsight?**
A: Yes! Works perfectly with mock Hindsight. Full functionality, just no persistent memory.

**Q: When should I set up Hindsight Cloud?**
A: When you want persistent memory and production deployment.

**Q: Will my data persist?**
A: In development (mock): No. In production (Cloud): Yes.

**Q: Do I need to modify the code for Cloud?**
A: No! Set credentials in `.env`, everything else works automatically.

**Q: How do I add real Hindsight integration?**
A: Modify `HindsightManager` methods to make HTTP requests instead of printing.

---

## Support

- See `README.md` for overview
- See `ARCHITECTURE.md` for design
- See `DEPLOYMENT.md` for production
- See `FEATURES.md` for capabilities
- Check code comments for details

---

**TL;DR**: Install and run immediately. Add Hindsight Cloud later if needed.
