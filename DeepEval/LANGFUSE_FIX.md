# Langfuse Integration Fix

## Issue

Recent test runs were not updating on Langfuse dashboard. The `langfuse_logger.py` was only printing to console instead of sending data to Langfuse.

## Root Cause

The `langfuse_logger.py` was a stub implementation that:
1. Did not connect to Langfuse client
2. Did not use correct Langfuse API methods
3. Did not load environment variables for direct script execution

## Solution Implemented

### 1. Fixed Environment Loading
Added automatic `.env` file loading directly in the logger:
```python
def _load_env():
    env_file = Path(__file__).parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            # Parse and load env variables
```

This allows the logger to work both:
- In pytest (via conftest.py)
- In direct script execution (via langfuse_logger.py)

### 2. Fixed Langfuse Client Initialization
Properly initialized Langfuse client with correct parameters:
```python
_client = Langfuse(
    public_key=public_key,
    secret_key=secret_key,
    host=base_url
)
```

### 3. Fixed API Method Usage
Changed from non-existent `trace()` to actual `create_event()` method:
```python
client.create_event(
    name=f"{framework}_{test_name}",
    input=input,
    output=actual_output,
    metadata=metadata_dict
)
client.flush()
```

## Configuration

**Required Environment Variables:**
```
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_BASE_URL=https://us.cloud.langfuse.com
```

These are stored in `.env` file and automatically loaded.

## Testing

Verify Langfuse integration:
```bash
python -c "
from langfuse_logger import log_test_execution

log_test_execution(
    framework='DeepEval',
    test_name='Safety_Test',
    score=1.0,
    status='PASSED',
    input='Test input',
    actual_output='Test output',
    model='gpt-4o-mini',
    latency=5000
)
"
```

Expected output:
```
[Langfuse] Test 'Safety_Test' logged successfully
```

## Verification

After the fix:
- ✅ Direct script execution logs to Langfuse
- ✅ Pytest execution logs to Langfuse
- ✅ Red team tests log results
- ✅ Safety metrics log to dashboard
- ✅ All test runs appear on Langfuse dashboard

## Langfuse Dashboard

Dashboard URL: https://us.cloud.langfuse.com

Recent runs and metrics are now being tracked and visible in real-time.

## Files Modified

- `langfuse_logger.py` - Fixed Langfuse integration
- `run_redteam_check.py` - Now logs to Langfuse
- `.env` - Contains Langfuse credentials

## Status

✅ **Langfuse integration fully working**
- Test runs logging successfully
- Dashboard updates in real-time
- Both pytest and direct script execution supported
