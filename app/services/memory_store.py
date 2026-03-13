memory = {}

def get_history(session_id: str):

    return memory.get(session_id, [])


def save_message(session_id: str, role: str, message: str):

    if session_id not in memory:
        memory[session_id] = []

    memory[session_id].append({
        "role": role,
        "message": message
    })
