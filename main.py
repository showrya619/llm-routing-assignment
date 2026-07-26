from fastapi import FastAPI

from config import load_config
from models import ChatRequest, ChatResponse
from providers import MockProvider
from routing import PercentageRouter, RoundRobinRouter


app = FastAPI()


config = load_config()

providers = []

for llm in config["llms"]:
    provider = MockProvider(
        name=llm["name"],
        model=llm["model"],
    )
    providers.append(provider)


routing_strategy = config["routing"]["strategy"]

if routing_strategy == "round_robin":
    router = RoundRobinRouter(providers)
elif routing_strategy == "percentage":
    configured_weights = config["routing"]["weights"]
    weights = []

    for provider in providers:
        weight = configured_weights[provider.name]
        weights.append(weight)

    router = PercentageRouter(providers, weights)
else:
    raise ValueError(f"Unknown routing strategy: {routing_strategy}")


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
