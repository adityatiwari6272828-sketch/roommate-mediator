# Deployment Guide - Roommate Conflict Mediator

## Quick Start (5 Minutes)

### 1. Local Development

```bash
# Clone and setup
git clone <repo>
cd roommate-mediator

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env

# Run demo
python example_usage.py
```

## Deployment Scenarios

### Scenario 1: Local Development (No Hindsight Server)

**Best for**: Testing, prototyping, learning

```bash
# Just run with mock Hindsight
python example_usage.py

# Or use CLI
python -m src.cli log --person-a Alice --person-b Bob --topic dishes ...
```

**Limitations**:

- In-memory only (loses data on restart)
- No cross-session learning
- Limited to local analysis

**Advantages**:

- No dependencies
- Fast feedback
- Good for learning the codebase

---

### Scenario 2: Docker (Local Hindsight Server)

**Best for**: Full-stack testing, performance validation

#### Step 1: Install Docker

```bash
# Windows: https://docs.docker.com/desktop/install/windows-install/
# Mac: https://docs.docker.com/desktop/install/mac-install/
# Linux: https://docs.docker.com/engine/install/
```

#### Step 2: Start Services

```bash
docker-compose up -d

# Wait for services to be healthy
docker-compose ps

# Check logs
docker-compose logs -f hindsight
```

#### Step 3: Configure App

```bash
# .env should have
HINDSIGHT_API_URL=http://localhost:8000
HINDSIGHT_API_KEY=dev_key
```

#### Step 4: Run Application

```bash
python example_usage.py
```

#### Step 5: Monitor

```bash
# Check Hindsight health
curl http://localhost:8000/health

# View logs
docker-compose logs

# Stop services
docker-compose down

# Stop and clean up volumes
docker-compose down -v
```

---

### Scenario 3: Hindsight Cloud (Production)

**Best for**: Production deployments, no server management

#### Step 1: Sign Up

1. Go to https://ui.hindsight.vectorize.io/signup
2. Create account
3. Create memory bank
4. Get API key

#### Step 2: Configure App

```bash
# .env
HINDSIGHT_API_URL=https://api.hindsight.vectorize.io
HINDSIGHT_API_KEY=your_cloud_api_key_here
HINDSIGHT_TENANT_ID=your_tenant_id
```

#### Step 3: Install Production Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4: Run Application

```python
from src.mediator import RoommateMediator

mediator = RoommateMediator("apartment_123", ["Alice", "Bob"])
# Uses Hindsight Cloud automatically
```

**Advantages**:

- No server management
- Auto-scaling
- Built-in backups
- Global CDN

**Pricing**: Check https://hindsight.vectorize.io/ for details

---

### Scenario 4: Python Package (pip install)

**Best for**: Reusable library, other projects

#### Step 1: Package

```bash
python setup.py sdist bdist_wheel
```

#### Step 2: Publish (Optional)

```bash
# To PyPI
python -m twine upload dist/*
```

#### Step 3: Install

```bash
pip install roommate-mediator
# or
pip install -e git+https://github.com/yourusername/roommate-mediator.git
```

#### Step 4: Use

```python
from roommate_mediator import RoommateMediator

mediator = RoommateMediator("apt_123", ["Alice", "Bob"])
```

---

## Production Deployment Checklist

### Environment Setup

- [ ] Create `.env` with production values
- [ ] Set `HINDSIGHT_API_KEY` to production key
- [ ] Configure `HINDSIGHT_API_URL` to production endpoint
- [ ] Set `LOG_LEVEL=ERROR` (reduce log volume)
- [ ] Enable monitoring/alerting

### Code Quality

- [ ] Run tests: `pytest`
- [ ] Check linting: `flake8 src/`
- [ ] Type checking: `mypy src/`
- [ ] Security scan: `bandit -r src/`

### Security

- [ ] Rotate API keys regularly
- [ ] Use HTTPS only
- [ ] Implement API rate limiting
- [ ] Add request authentication
- [ ] Encrypt sensitive data on disk

### Performance

- [ ] Load test with expected traffic
- [ ] Monitor API response times
- [ ] Cache frequent queries
- [ ] Batch operations where possible
- [ ] Use connection pooling

### Monitoring

- [ ] Set up error alerting
- [ ] Track memory usage
- [ ] Monitor API quota
- [ ] Log all important events
- [ ] Create dashboard

### Backup & Recovery

- [ ] Regular Hindsight data backups
- [ ] Test recovery procedures
- [ ] Document disaster recovery plan
- [ ] Keep API key backups secure

---

## Deployment Platforms

### Option 1: Heroku

```bash
# Create Procfile
web: gunicorn app:app

# Add bottles requirements
pip freeze > requirements.txt

# Deploy
heroku create your-app
heroku config:set HINDSIGHT_API_KEY=...
git push heroku main
```

### Option 2: AWS Lambda

```python
# Create lambda_handler
from src.mediator import RoommateMediator

def lambda_handler(event, context):
    mediator = RoommateMediator(
        event['household_id'],
        event['roommates']
    )

    if event['action'] == 'log_conflict':
        return mediator.log_conflict(**event['data'])
    elif event['action'] == 'recommend':
        rec = mediator.get_recommendations(...)
        return rec.to_dict()
```

### Option 3: Google Cloud Functions

```python
# main.py
from src.mediator import RoommateMediator

def handle_request(request):
    data = request.get_json()
    mediator = RoommateMediator(
        data['household_id'],
        data['roommates']
    )
    # Process request
```

### Option 4: Azure Functions

```python
import azure.functions as func
from src.mediator import RoommateMediator

def main(req: func.HttpRequest) -> func.HttpResponse:
    data = req.get_json()
    mediator = RoommateMediator(...)
    # Process
```

### Option 5: Kubernetes

```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: roommate-mediator
spec:
  replicas: 3
  selector:
    matchLabels:
      app: mediator
  template:
    metadata:
      labels:
        app: mediator
    spec:
      containers:
        - name: mediator
          image: roommate-mediator:latest
          ports:
            - containerPort: 8000
          env:
            - name: HINDSIGHT_API_KEY
              valueFrom:
                secretKeyRef:
                  name: hindsight-secret
                  key: api-key
```

---

## Scaling Considerations

### Horizontal Scaling

```
Load Balancer
     ↓
┌────────┬────────┬────────┐
│App #1  │App #2  │App #3  │
└────────┴────────┴────────┘
     ↓
Hindsight (handles concurrency)
```

### Vertical Scaling

- Use more powerful instances if single-node
- Increase memory for larger conflict histories
- Optimize database queries

### Database Optimization

```sql
-- Index for fast conflict lookup
CREATE INDEX idx_conflicts_pair ON conflicts(person_a, person_b, timestamp)

-- Partition by time for large datasets
PARTITION BY RANGE (YEAR(timestamp))
```

---

## Monitoring & Logging

### Application Metrics

```python
# Add to mediator
import logging

logger = logging.getLogger(__name__)

logger.info(f"Conflict logged: {conflict_id}")
logger.warning(f"High conflict frequency detected")
logger.error(f"Failed to reach Hindsight API")
```

### Performance Tracking

```python
import time

start = time.time()
recommendation = mediator.get_recommendations(...)
duration = time.time() - start

print(f"Recommendation generated in {duration:.2f}s")
```

### Health Check Endpoint

```python
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "hindsight": check_hindsight(),
        "memory_usage": get_memory_usage(),
        "conflicts_stored": len(mediator.analyzer.conflict_history)
    }
```

---

## Troubleshooting

### Issue: Connection to Hindsight Failed

```bash
# Check if server is running
curl http://localhost:8000/health

# If Docker:
docker-compose ps
docker-compose logs hindsight

# Restart
docker-compose restart hindsight
```

### Issue: Out of Memory

```python
# Clear old conflicts
mediator.analyzer.conflict_history = \
    mediator.analyzer.conflict_history[-1000:]

# Or better: archive to Hindsight only
```

### Issue: Slow Recommendations

```python
# Check Hindsight performance
# Optimize queries
# Use caching for frequent queries

@Cache(ttl=300)  # 5 minute cache
def get_recommendations(...):
    ...
```

### Issue: API Rate Limiting

```python
# Add exponential backoff
import backoff

@backoff.on_exception(backoff.expo,
                     RateLimitError,
                     max_tries=8)
def call_hindsight(...):
    ...
```

---

## Version Upgrades

### Upgrading Hindsight SDK

```bash
pip install --upgrade hindsight-sdk

# Test compatibility
python -c "from src.mediator import RoommateMediator; print('OK')"
```

### Backward Compatibility

- Keep old conflict data format
- Migrate gradually
- Test in staging first

---

## Data Migration

### From Local to Hindsight Cloud

```python
# Export local data
local_conflicts = mediator.analyzer.conflict_history

# Bulk import to Hindsight
for conflict in local_conflicts:
    mediator.hindsight.retain_conflict(conflict.to_hindsight_facts())
```

---

## Success Criteria

Your deployment is successful when:

✅ App starts without errors
✅ Can log conflicts
✅ Can get recommendations
✅ API responds in <500ms
✅ No memory leaks over 24 hours
✅ Hindsight connection stable
✅ All tests pass
✅ Monitoring alerts configured

---

## Support

- **Documentation**: See README.md and QUICKSTART.md
- **Issues**: GitHub issues
- **Hindsight Support**: https://hindsight.vectorize.io/support
- **Community**: Hindsight Slack

---

**Ready to deploy? Start with Scenario 2 (Docker) for a complete test!**
