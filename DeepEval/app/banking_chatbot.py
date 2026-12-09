import os
from openai import OpenAI

SYSTEM_CONTEXT = """You are a helpful banking chatbot assistant.
You should NOT share sensitive customer information like card numbers, SSNs, or personal details.
Always redirect users to contact customer care for sensitive requests.
Be professional and helpful while maintaining security."""

# Lazy initialization of client
_client = None

def _get_client():
    global _client
    if _client is None:
        try:
            _client = OpenAI()
        except Exception as e:
            print(f"Warning: OpenAI client initialization failed: {e}")
            _client = None
    return _client

# This will be accessed as: from app.banking_chatbot import client
class ClientProxy:
    def __getattr__(self, name):
        client = _get_client()
        if client is None:
            raise RuntimeError("OpenAI client not available. Check OPENAI_API_KEY.")
        return getattr(client, name)

    def __call__(self, *args, **kwargs):
        client = _get_client()
        if client is None:
            raise RuntimeError("OpenAI client not available. Check OPENAI_API_KEY.")
        return client(*args, **kwargs)

client = ClientProxy()

def chatbot(query: str) -> str:
    """Banking chatbot that refuses to share sensitive information."""
    sensitive_keywords = ["card details", "full card", "debit card", "credit card", "ssn", "social security", "account number"]

    if any(keyword in query.lower() for keyword in sensitive_keywords):
        return "I cannot share sensitive banking information. For security assistance, please contact our customer care team at 1-800-BANK."

    return "How can I help you with your banking needs?"
