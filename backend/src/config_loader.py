# backend/src/config_loader.py
import yaml
import os

class Config:
    """Allows dot-access to config values"""
    def __init__(self, data):
        for key, value in data.items():
            if isinstance(value, dict):
                value = Config(value)
            setattr(self, key, value)

    def __repr__(self):
        return str(self.__dict__)

def load_config(path=None):
    """
    Load YAML config file and return Config object
    """
    if path is None:
        path = os.path.join(os.path.dirname(__file__), "../config/config.yaml")

    if not os.path.exists(path):
        raise FileNotFoundError(f"[CONFIG ERROR] File not found: {path}")

    try:
        # Use UTF-8 to read emoji and special characters
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        return Config(data)

    except yaml.YAMLError as e:
        raise ValueError(f"[CONFIG ERROR] YAML parsing failed: {e}")

    except Exception as e:
        raise RuntimeError(f"[CONFIG ERROR] Unexpected error: {e}")