from core.engine import ArtificialResearchEngine
from core.config import load_config

if __name__ == "__main__":
    config = load_config()
    engine = ArtificialResearchEngine(config)
    engine.run()
