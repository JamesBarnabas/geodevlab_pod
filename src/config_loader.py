
from pathlib import Path
import yaml


def load_config(config_path: str | Path) -> dict:
    """
    Load project configuration from a YAML file.

    Parameters
    ----------
    config_path : str | Path
        Location of the YAML configuration file.

    Returns
    -------
    dict
        Configuration settings.
    """

    config_path = Path(config_path)

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    with config_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError(
            f"Configuration file must contain a dictionary "
            f"at the top level: {config_path}"
        )

    return config
