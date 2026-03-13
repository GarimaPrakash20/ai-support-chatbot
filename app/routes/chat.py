from fastapi import APIRouter
from app.models.chat_models import ChatRequest
from app.services.memory_store import get_history, save_message
from app.services.prompt_builder import build_prompt
from app.services.llm import generate_response
from app.services.intent_detector import detect_intent

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):

    history = get_history(request.session_id)

    intent = detect_intent(request.message)

    prompt = build_prompt(history, request.message, intent)

    response = generate_response(prompt)

    save_message(request.session_id, "user", request.message)
    save_message(request.session_id, "assistant", response)

    return {
        "intent": intent,
        "response": response
    }
