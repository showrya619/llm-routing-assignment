import random

from providers import MockProvider


class RoundRobinRouter:
    def __init__(self, providers: list[MockProvider]):
        self.providers = providers
        self.next_index = 0

    def select(self) -> MockProvider:
        #loop providers based on index for round_robin
        provider = self.providers[self.next_index]
        self.next_index = (self.next_index + 1) % len(self.providers)
        return provider


class PercentageRouter:
    def __init__(
        self,
        providers: list[MockProvider],
        weights: list[int],
    ):
        self.providers = providers
        self.weights = weights

    def select(self) -> MockProvider:
        # Randomly select using percentage weights.
        selected = random.choices(
            self.providers,
            weights=self.weights,
            k=1,
        )
        return selected[0]
