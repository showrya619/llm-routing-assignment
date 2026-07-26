import asyncio

import httpx

from main import app


async def post_chat(prompt: str):
    transport = httpx.ASGITransport(app=app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        return await client.post(
            "/chat",
            json={"prompt": prompt},
        )


def test_chat_returns_llm_and_response():
    response = asyncio.run(post_chat("Hello"))
    body = response.json()

    assert response.status_code == 200
    assert body["llm"] in [
        "mock-smart",
        "mock-fast",
        "mock-small",
    ]
    assert "Mock answer to: Hello" in body["response"]


def test_chat_rejects_blank_prompt():
    response = asyncio.run(post_chat("   "))

    assert response.status_code == 422
    assert response.json() == {
        "error": "Invalid request",
        "details": [
            {
                "field": "prompt",
                "message": "Value error, Prompt must not be blank",
            }
        ],
    }
