import yaml


def validate_llms(llms):
    # Check LLMs exist, have all required fields, and is unique
    if not llms:
        raise ValueError("At least one LLM must be configured")

    llm_names = []
    required_fields = ["name", "provider", "model", "api_key"]

    for llm in llms:
        for field in required_fields:
            if not llm.get(field):
                raise ValueError(f"LLM field is required: {field}")

        if llm["name"] in llm_names:
            raise ValueError(f"Duplicate LLM name: {llm['name']}")

        llm_names.append(llm["name"])

    return llm_names


def validate_routing(routing, llm_names):
    # Check the strategy and validate percentage weights to 100
    if not routing:
        raise ValueError("Routing configuration is required")

    strategy = routing.get("strategy")

    if strategy not in ["round_robin", "percentage"]:
        raise ValueError(f"Unknown routing strategy: {strategy}")

    if strategy == "percentage":
        weights = routing.get("weights")

        if not weights:
            raise ValueError(
                "Weights are required for percentage routing"
            )

        if set(weights.keys()) != set(llm_names):
            raise ValueError(
                "Weights must be provided for every configured LLM"
            )

        for weight in weights.values():
            if weight <= 0:
                raise ValueError(
                    "Percentage weights must be greater than zero"
                )

        if sum(weights.values()) != 100:
            raise ValueError(
                "Percentage weights must add up to 100"
            )


def validate_config(config):
    # Check config not empty
    if not config:
        raise ValueError("Configuration file cannot be empty")

    llm_names = validate_llms(config.get("llms"))
    validate_routing(config.get("routing"), llm_names)


def load_config():
    # Read config.yaml and validate
    with open("config.yaml", "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    validate_config(config)

    return config
