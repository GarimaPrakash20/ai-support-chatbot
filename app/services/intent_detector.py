def detect_intent(message: str):

    message = message.lower()

    if "refund" in message:
        return "refund_request"

    elif "payment" in message or "billing" in message:
        return "billing_issue"

    elif "login" in message or "password" in message:
        return "account_access"

    elif "slow" in message or "error" in message or "not working" in message:
        return "technical_issue"

    else:
        return "general_query"
