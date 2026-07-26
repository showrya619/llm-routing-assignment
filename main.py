from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from config import load_config
from models import ChatRequest, ChatResponse
from providers import create_provider
from routing import PercentageRouter, RoundRobinRouter


app = FastAPI()


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    request: Request,
    exception: RequestValidationError,
):
    # Convert Pydantic validation errors into a simple client response.
    errors = []

    for error in exception.errors():
        field = str(error["loc"][-1])
        message = error["msg"]

        errors.append(
            {
                "field": field,
                "message": message,
            }
        )

    return JSONResponse(
        status_code=422,
        content={
            "error": "Invalid request",
            "details": errors,
        },
    )


config = load_config()

providers = []

for llm in config["llms"]:
    provider = create_provider(llm)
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
async def chat(request: ChatRequest) -> ChatResponse:
    provider = router.select()
    answer = provider.chat(request.prompt)

    return ChatResponse(
        llm=provider.name,
        response=answer,
    )
