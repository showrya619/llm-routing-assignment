# LLM Routing Gateway

This project is a small FastAPI gateway that:

1. Receives a prompt at `POST /chat`.
2. Selects an LLM using the configured routing strategy.
3. Sends the prompt to a mock LLM provider.
4. Returns the selected LLM name and its response.

The project uses mock providers, so no real API key is required.

## Project structure

```text
.
├── main.py
├── config.py
├── config.yaml
├── models.py
├── providers.py
├── routing.py
├── requirements.txt
└── tests/
```

- `main.py` creates the FastAPI app and `/chat` route.
- `config.py` loads and validates `config.yaml`.
- `models.py` contains the request and response models.
- `providers.py` contains the mock LLM provider.
- `routing.py` contains both routing strategies.
- `tests/` contains the automated tests.

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Configure LLMs

LLMs are configured in `config.yaml`.

```yaml
llms:
  - name: mock-smart
    provider: mock
    model: smart-model
    api_key: not-required
```

Each LLM needs:

- A unique `name`
- A `provider`
- A `model`
- An `api_key`

The mock provider does not use its API key. In a real application, secrets
should come from environment variables or a secret manager.

## Round-robin routing

Round robin selects every LLM one by one:

```yaml
routing:
  strategy: round_robin
```

Example order:

```text
mock-smart → mock-fast → mock-small → mock-smart
```

## Percentage routing

Percentage routing selects LLMs using weighted random selection:

```yaml
routing:
  strategy: percentage
  weights:
    mock-smart: 60
    mock-fast: 30
    mock-small: 10
```

The weights must:

- Include every configured LLM name
- Be greater than zero
- Add up to 100

Change only `config.yaml` and restart the application to switch strategies.

## Run the application

```bash
uvicorn main:app --reload
```

The API runs at:

```text
http://127.0.0.1:8000
```

Swagger documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Test the chat endpoint

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"prompt":"What is the capital of France?"}'
```

Example response:

```json
{
  "llm": "mock-smart",
  "response": "[smart-model] Mock answer to: What is the capital of France?"
}
```

The selected LLM can be different when percentage routing is active.

## Run automated tests

```bash
python -m pytest -q
```

The tests cover:

- Round-robin routing
- Percentage routing
- Configuration validation
- The `/chat` endpoint
- Invalid prompt responses
