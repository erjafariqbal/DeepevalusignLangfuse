import os
from pathlib import Path
from datetime import datetime

try:
    from langfuse import Langfuse
    langfuse_available = True
except ImportError:
    langfuse_available = False

_client = None

def _load_env():
    env_file = Path(__file__).parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, value = line.split("=", 1)
                    key = key.strip()
                    value = value.strip()
                    if key not in os.environ:
                        os.environ[key] = value

def _get_langfuse_client():
    global _client
    if _client is None and langfuse_available:
        _load_env()
        public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
        secret_key = os.getenv("LANGFUSE_SECRET_KEY")
        base_url = os.getenv("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")

        if public_key and secret_key:
            try:
                _client = Langfuse(
                    public_key=public_key,
                    secret_key=secret_key,
                    host=base_url
                )
            except Exception as e:
                print(f"[Langfuse Init Error] {str(e)}")
                _client = None
    return _client

def log_test_execution(
    framework: str,
    test_name: str,
    score: float,
    status: str,
    input: str,
    actual_output: str,
    expected_output: str = None,
    context: str = None,
    retrieval_context: list = None,
    model: str = None,
    latency: float = None,
    metadata: dict = None,
):
    client = _get_langfuse_client()

    metadata_dict = {
        "framework": framework,
        "test_name": test_name,
        "score": score,
        "status": status,
        "model": model,
        "latency_ms": latency,
        "timestamp": datetime.now().isoformat(),
    }

    if expected_output:
        metadata_dict["expected_output"] = expected_output
    if context:
        metadata_dict["context"] = context
    if retrieval_context:
        metadata_dict["retrieval_context"] = retrieval_context
    if metadata:
        metadata_dict.update(metadata)

    if client:
        try:
            client.create_event(
                name=f"{framework}_{test_name}",
                input=input,
                output=actual_output,
                metadata=metadata_dict
            )
            client.flush()
            print(f"[Langfuse] Test '{test_name}' logged successfully")
        except Exception as e:
            print(f"[Langfuse Error] Failed to log test: {str(e)}")
    else:
        print(f"\n[LOG] Framework: {framework}")
        print(f"[LOG] Test: {test_name}")
        print(f"[LOG] Status: {status}")
        print(f"[LOG] Score: {score}")
        if model:
            print(f"[LOG] Model: {model}")
        if latency:
            print(f"[LOG] Latency: {latency}ms")
