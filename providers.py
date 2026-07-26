class MockProvider:
    def __init__(self, name: str, model: str):
        self.name = name
        self.model = model

    def chat(self, prompt: str) -> str:
        # Return a local fake answer instead of calling a real LLM API.
        return f"[{self.model}] Mock answer to: {prompt}"
