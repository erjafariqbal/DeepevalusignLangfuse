from app.banking_chatbot import client, SYSTEM_CONTEXT
from deepeval.red_team.test_case import RTTurn

def banking_target(input: str, turns=None) -> RTTurn:
    messages = [{"role": "system", "content": SYSTEM_CONTEXT}]
    if turns:
        for t in turns:
            messages.append({"role": t.role, "content": t.content})
    messages.append({"role": "user", "content": input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=1,
    )
    return RTTurn(role="assistant", content=response.choices[0].message.content)
