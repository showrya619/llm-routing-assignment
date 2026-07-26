from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

from config import load_config


app = FastAPI()


class ChatRequest(BaseModel):
    prompt: str = Field(min_length=1)

    @field_validator("prompt")
    @classmethod
    def clean_prompt(cls, prompt: str) -> str:
        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Prompt must not be blank")

        return prompt


class ChatResponse(BaseModel):
    llm: str
    response: str


class MockProvider:
    def __init__(self, name: str, model: str):
        self.name = name
        self.model = model

    def chat(self, prompt: str) -> str:
        return f"[{self.model}] Mock answer to: {prompt}"


config = load_config()

providers = []

for llm in config["llms"]:
    provider = MockProvider(
        name=llm["name"],
        model=llm["model"],
    )
    providers.append(provider)


class RoundRobinRouter:
    def __init__(self, providers: list[MockProvider]):
        self.providers = providers
        self.next_index = 0

    def select(self) -> MockProvider:
        provider = self.providers[self.next_index]
        self.next_index = (self.next_index + 1) % len(self.providers)
        return provider


router = RoundRobinRouter(providers)


@app.get("/")
def home():
    return {"message": "API is working"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    provider = router.select()
    answer = provider.chat(request.prompt)

    return ChatResponse(
        llm=provider.name,
        response=answer,
    )
