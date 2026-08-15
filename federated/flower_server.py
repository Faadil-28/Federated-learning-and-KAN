"""
Flower Federated Learning server.
Runs the FedAvg aggregation strategy over gRPC.
"""
import flwr as fl
from flwr.server.strategy import FedAvg

import yaml
from pathlib import Path

CONFIGS_DIR = Path(__file__).resolve().parent.parent / "configs"


def load_config() -> dict:
    config_path = CONFIGS_DIR / "network_config.yaml"
    if config_path.exists():
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {
        "server_address": "0.0.0.0:8080",
        "num_rounds": 3,
        "min_clients": 2,
        "fraction_fit": 1.0,
        "fraction_evaluate": 1.0,
    }


def start_flower_server():
    """Launch the Flower aggregation server."""
    config = load_config()

    strategy = FedAvg(
        fraction_fit=config.get("fraction_fit", 1.0),
        fraction_evaluate=config.get("fraction_evaluate", 1.0),
        min_fit_clients=config.get("min_clients", 2),
        min_evaluate_clients=config.get("min_clients", 2),
        min_available_clients=config.get("min_clients", 2),
    )

    print(f"[Flower] Starting FL server on {config['server_address']}")
    print(f"[Flower] Rounds: {config['num_rounds']}, Min clients: {config['min_clients']}")

    fl.server.start_server(
        server_address=config["server_address"],
        config=fl.server.ServerConfig(num_rounds=config["num_rounds"]),
        strategy=strategy,
    )


if __name__ == "__main__":
    start_flower_server()
