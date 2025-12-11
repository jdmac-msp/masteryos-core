# app/core/llm/openai_client.py

import httpx
from openai import AsyncOpenAI
from app.core.config import settings

headers = {
    "OpenAI-Beta": "assistants=v2"
}

http_client = httpx.AsyncClient(headers=headers)

openai_client = AsyncOpenAI(
    api_key=settings.OPENAI_API_KEY,
    http_client=http_client
)
