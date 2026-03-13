# AI Customer Support Bot with Memory

## Overview

AI Customer Support Bot is a backend service that simulates an intelligent support assistant.
It uses a language model to generate responses, maintains conversation memory across sessions, and performs basic intent detection to better understand user requests.

The project demonstrates how modern AI assistants are built using a combination of:

* LLM-powered responses
* conversation memory
* intent classification
* structured backend APIs

This project is designed as a **developer-focused learning project** for building production-style AI services using Python and FastAPI.

---

## Features

### Conversation Memory

The bot stores conversation history per session so it can respond with context.

Example:

User: My internet is slow
Bot: Try restarting your router.

User: I already restarted it
Bot: Let's check if other devices are consuming bandwidth.

---

### Intent Detection

User messages are classified into common support intents such as:

* technical_issue
* refund_request
* billing_issue
* account_access
* general_query

Intent detection helps the system generate more accurate support responses.

---

### LLM-Powered Responses

The assistant uses a lightweight language model to generate contextual responses based on:

* conversation history
* detected user intent
* the latest user message

---

### Session-Based Chat API

Each user interaction is tied to a `session_id`, allowing the system to maintain separate conversation contexts for multiple users.

---

## Tech Stack

* Python
* FastAPI
* Transformers
* Torch
* LLM (Phi-2)
* Uvicorn

---

## Project Structure

```
ai-support-chatbot
│
├── app
│   ├── main.py
│
│   ├── routes
│   │   └── chat.py
│
│   ├── services
│   │   ├── memory_store.py
│   │   ├── intent_detector.py
│   │   ├── prompt_builder.py
│   │   └── llm.py
│
│   └── models
│       └── chat_models.py
│
└── requirements.txt
```

---

## Installation

### 1. Clone the Repository

```
git clone <repo-url>
cd ai-support-chatbot
```

### 2. Create Virtual Environment

```
python -m venv myvenv
source myvenv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

If you do not have a requirements file, install manually:

```
pip install fastapi uvicorn transformers torch
```

---

## Running the Application

Start the FastAPI server:

```
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Chat Endpoint

```
POST /chat
```

Request Body:

```
{
  "session_id": "user1",
  "message": "My internet is slow"
}
```

Response:

```
{
  "intent": "technical_issue",
  "response": "If your internet is slow, try restarting your modem and router."
}
```

---

## How It Works

1. User sends a message to the `/chat` endpoint.
2. The system detects the **intent** of the message.
3. Previous conversation history for that session is retrieved.
4. A prompt is constructed using history + intent + message.
5. The language model generates a response.
6. The new conversation turn is stored in memory.

---

## Example Interaction

Request:

```
{
  "session_id": "user123",
  "message": "I want a refund"
}
```

Response:

```
{
  "intent": "refund_request",
  "response": "I'm sorry to hear that. Refund requests can be processed within 30 days of purchase."
}
```

---

## Limitations

* Conversation memory is stored in-memory and resets when the server restarts.
* Intent detection is rule-based and may not cover all cases.
* The language model used is lightweight and may occasionally generate irrelevant text.

---

## Future Improvements

Possible enhancements for this project:

* Persistent conversation storage using a database
* AI-based intent classification
* Support ticket creation when issues cannot be resolved
* Streaming responses for real-time chat experience
* Integration with knowledge base or FAQ retrieval

---

## Learning Goals

This project demonstrates:

* Building AI-powered backend services
* Integrating LLMs with APIs
* Designing modular AI service architectures
* Implementing conversation memory
* Creating developer-friendly AI tools

---

## License

This project is for educational and learning purposes.

