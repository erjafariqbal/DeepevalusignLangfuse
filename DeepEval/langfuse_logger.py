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
    """Stub logger for test execution results."""
    print(f"\n[LOG] Framework: {framework}")
    print(f"[LOG] Test: {test_name}")
    print(f"[LOG] Status: {status}")
    print(f"[LOG] Score: {score}")
    if model:
        print(f"[LOG] Model: {model}")
    if latency:
        print(f"[LOG] Latency: {latency}ms")
