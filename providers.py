class MockProvider:
    def __init__(self, name: str, model: str):
        self.name = name
        self.model = model

    def chat(self, prompt: str) -> str:
        # Return a fake instead of calling  real LLM.
        return f"[{self.model}] Mock answer to: {prompt}"


def create_provider(llm_config):
    # Create the provider requested in the LLM configuration.
    provider_type = llm_config["provider"]

    if provider_type == "mock":
        return MockProvider(
            name=llm_config["name"],
            model=llm_config["model"],
        )

    raise ValueError(f"Unsupported provider: {provider_type}")
