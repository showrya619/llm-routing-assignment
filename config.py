import yaml


def load_config():
    with open("config.yaml", "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    strategy = config["routing"]["strategy"]

    if strategy == "percentage":
        weights = config["routing"].get("weights")

        if not weights:
            raise ValueError(
                "Weights are required for percentage routing"
            )

        if sum(weights.values()) != 100:
            raise ValueError(
                "Percentage weights must add up to 100"
            )

    return config
