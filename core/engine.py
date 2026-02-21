import time
from .mt5_connector import MT5Connector
from .strategy_generator import StrategyGenerator
from .backtester import Backtester
from .research_lab import ResearchLab
from .deployment_manager import DeploymentManager

class ArtificialResearchEngine:

    def __init__(self, config):
        self.config = config
        self.mt5 = MT5Connector()
        self.generator = StrategyGenerator(config)
        self.backtester = Backtester()
        self.lab = ResearchLab()
        self.deployer = DeploymentManager(config)

    def run(self):
        print("V8 Artificial Trading Researcher Started")

        while True:

            strategies = self.generator.generate()

            tested = []
            for strat in strategies:
                result = self.backtester.evaluate(strat)
                tested.append(result)

            ranked = self.lab.rank(tested)

            best = self.deployer.select_for_deployment(ranked)

            if best:
                decision = self.deployer.trade_decision(best)
                self.mt5.execute(decision)

            time.sleep(15)
