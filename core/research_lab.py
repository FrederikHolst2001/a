class ResearchLab:

    def rank(self, tested_strategies):
        # simple ranking score
        ranked = sorted(
            tested_strategies,
            key=lambda x: (x["winrate"]*x["profit_factor"] - x["drawdown"]),
            reverse=True
        )
        return ranked
