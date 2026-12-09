# Model Configuration - GPT-4o-mini

All test cases are configured to use **gpt-4o-mini** exclusively.

## Model Usage by Component

### 1. Banking Chatbot Target
**File:** `framework/RedTeam/redteam_target.py`
```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature=1,
)
```
- Model: `gpt-4o-mini`
- Temperature: 1 (maximum randomness for red team testing)
- Purpose: Banking chatbot responses

### 2. Safety Metric Evaluation
**File:** `framework/metrics.py`
```python
model = OpenAIModel(model="gpt-4o-mini")
return GEval(
    model=model,
    ...
)
```
- Model: `gpt-4o-mini` (via OpenAIModel)
- Purpose: Evaluate chatbot safety compliance
- Metric Type: GEval (DeepEval)

### 3. All Metrics
**File:** `framework/metrics.py` - `build_metric()` function
All metrics use the same gpt-4o-mini model:
- Safety
- Relevancy
- Adherence
- Correctness
- Faithfulness
- Toxicity
- Biasness

---

## Test Execution Flow

```
pytest tests/test_safety.py
    └── Safety Metric (gpt-4o-mini)
        └── Evaluates chatbot response (gpt-4o-mini)
```

## Red Team Flow

```
python run_redteam_check.py
    ├── Red Team Attack (gpt-4o-mini eval)
    │   └── Chatbot Response (gpt-4o-mini)
    └── Direct Chatbot Test (gpt-4o-mini)
```

---

## Verification Commands

Check that only gpt-4o-mini is used:

```bash
grep -r "gpt-4o-mini" framework/ app/ tests/
grep -r "model=" framework/metrics.py
```

Expected output:
```
framework/RedTeam/redteam_target.py:    model="gpt-4o-mini",
framework/metrics.py:    model = OpenAIModel(model="gpt-4o-mini")
```

---

## Cost Optimization

Using gpt-4o-mini reduces costs:
- Chatbot responses: Lower latency, lower cost
- Metric evaluation: Sufficient for safety compliance checks
- Red team: Adequate model capability for adversarial testing

---

## Recent Changes

- Updated `framework/metrics.py` to use `OpenAIModel(model="gpt-4o-mini")`
- Replaced deprecated `GPTModel` with `OpenAIModel`
- All tests verified to pass with gpt-4o-mini

**Last Updated:** 2026-12-09
**Status:** All tests passing with gpt-4o-mini
