from pathlib import Path

from src.config_loader import load_config
def test_load_config():
    config_path = Path("config/config.yaml")

    config = load_config(config_path)

    assert isinstance(config, dict)
    assert config["project"]["name"] == "Automated Spatial Data QA Tool"
    assert config["input"]["directory"] == "data/input"
    assert config["input"]["recursive"] is False