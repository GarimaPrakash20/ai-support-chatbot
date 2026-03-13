def build_prompt(history, question, intent):

    prompt = f"""
You are a professional customer support assistant.

User intent: {intent}

Respond in 1–2 sentences only.
Do NOT create new conversations.
Do NOT add additional questions unless necessary.

Conversation history:
"""

    for chat in history:
        prompt += f"{chat['role']}: {chat['message']}\n"

    prompt += f"user: {question}\nassistant:"

    return prompt
