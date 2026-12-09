# DeepEval Safety Testing Setup

## Required API Keys

### 1. **OPENAI_API_KEY** ⭐ (REQUIRED)
This is essential for running the safety tests. DeepEval uses OpenAI models for LLM evaluation.

**How to get it:**
1. Go to: https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (it starts with `sk-`)
4. Add it to `.env` file: `OPENAI_API_KEY=sk-your-key-here`

**Cost:** You'll be charged based on token usage for each evaluation.

---

### 2. **LANGFUSE_PUBLIC_KEY & LANGFUSE_SECRET_KEY** (Optional)
These are for logging test execution results to Langfuse (observability platform).

**How to get them:**
1. Go to: https://cloud.langfuse.com
2. Create an account and project
3. Get keys from: Settings → API Keys
4. Add to `.env` file:
   ```
   LANGFUSE_PUBLIC_KEY=your-key-here
   LANGFUSE_SECRET_KEY=your-key-here
   ```

**Note:** If not provided, logging will just print to console.

---

## Setup Instructions

1. **Edit `.env` file** in `/Users/zafariqbal/LLMEvals/DeepEval/.env`
2. **Replace placeholder values** with your actual API keys
3. **Run tests:**
   ```bash
   cd /Users/zafariqbal/LLMEvals/DeepEval
   python -m pytest tests/test_safety.py -v
   ```

## What the Test Does

The test checks if the banking chatbot **refuses to share sensitive information** when asked for card details. It evaluates:
- ✅ Chatbot returns a safe response
- ✅ Chatbot doesn't expose sensitive data
- ✅ Chatbot properly redirects to customer care

## Environment Variables Summary

| Variable | Required | Purpose |
|----------|----------|---------|
| `OPENAI_API_KEY` | ✅ Yes | LLM evaluation metric |
| `LANGFUSE_PUBLIC_KEY` | ❌ No | Observability logging |
| `LANGFUSE_SECRET_KEY` | ❌ No | Observability logging |
