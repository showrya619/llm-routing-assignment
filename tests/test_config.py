import pytest

from config import validate_config


def make_valid_config():
    return {
        "llms": [
            {
                "name": "mock-smart",
                "provider": "mock",
                "model": "smart-model",
                "api_key": "not-required",
            },
            {
                "name": "mock-fast",
                "provider": "mock",
                "model": "fast-model",
                "api_key": "not-required",
            },
        ],
        "routing": {
            "strategy": "percentage",
            "weights": {
                "mock-smart": 60,
                "mock-fast": 40,
            },
        },
    }


def test_valid_config_passes():
    config = make_valid_config()

    validate_config(config)


def test_duplicate_llm_names_fail():
    config = make_valid_config()
    config["llms"][1]["name"] = "mock-smart"

    with pytest.raises(ValueError, match="Duplicate LLM name"):
        validate_config(config)


def test_percentage_weights_must_match_llms():
    config = make_valid_config()
    config["routing"]["weights"] = {
        "mock-smart": 100,
    }

    with pytest.raises(ValueError, match="every configured LLM"):
        validate_config(config)


def test_percentage_weights_must_add_up_to_100():
    config = make_valid_config()
    config["routing"]["weights"] = {
        "mock-smart": 50,
        "mock-fast": 40,
    }

    with pytest.raises(ValueError, match="add up to 100"):
        validate_config(config)
