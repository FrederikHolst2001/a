import random

class StrategyGenerator:

    def __init__(self, config):
        self.population = config["strategy_population"]

    def generate(self):
        strategies = []
        for _ in range(self.population):
            strategies.append({
                "lookback": random.randint(5,100),
                "threshold": random.random(),
                "style": random.choice(["trend","mean_reversion","breakout"])
            })
        return strategies
