import random
from collections import Counter

from providers import MockProvider
from routing import PercentageRouter, RoundRobinRouter


def make_providers():
    return [
        MockProvider("mock-smart", "smart-model"),
        MockProvider("mock-fast", "fast-model"),
        MockProvider("mock-small", "small-model"),
    ]


def test_round_robin_selects_providers_one_by_one():
    providers = make_providers()
    router = RoundRobinRouter(providers)

    selected_names = []

    for _ in range(4):
        provider = router.select()
        selected_names.append(provider.name)

    assert selected_names == [
        "mock-smart",
        "mock-fast",
        "mock-small",
        "mock-smart",
    ]


def test_percentage_router_uses_configured_weights():
    random.seed(42)

    providers = make_providers()
    router = PercentageRouter(providers, [60, 30, 10])

    selected_names = []

    for _ in range(1000):
        provider = router.select()
        selected_names.append(provider.name)

    counts = Counter(selected_names)

    assert 550 <= counts["mock-smart"] <= 650
    assert 250 <= counts["mock-fast"] <= 350
    assert 50 <= counts["mock-small"] <= 150
