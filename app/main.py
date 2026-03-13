from fastapi import FastAPI
from app.routes.chat import router as chat_router
from app.services.knowledge_base import build_index
from app.data.support_docs import docs

app = FastAPI()

build_index(docs)

app.include_router(chat_router)
