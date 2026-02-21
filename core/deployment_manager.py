import random

class DeploymentManager:

    def __init__(self, config):
        self.threshold = config["deployment_threshold"]
        self.base_lot = config["base_lot"]

    def select_for_deployment(self, ranked):

        if not ranked:
            return None

        best = ranked[0]

        score = best["winrate"] * best["profit_factor"]

        if score > self.threshold:
            return best

        return None

    def trade_decision(self, best):

        action = "BUY" if random.random() > 0.5 else "SELL"

        return {
            "symbol": random.choice(["XAUUSD","EURUSD","BTCUSD"]),
            "action": action,
            "lot": self.base_lot
        }
