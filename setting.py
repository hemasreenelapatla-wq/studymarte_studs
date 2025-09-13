# config/settings.py

import yaml
import os

# Base directory of the project (parent of "config/")
BASE_DIR = os.path.dirname(os.path.dirname(_file_))

def load_config(path: str = None):
    """
    Loads YAML configuration file into a Python dictionary.
    Default path: config/config.yaml
    """
    config_path = path or os.path.join(os.path.dirname(_file_), "config.yaml")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

# Load the configuration at import time
CONFIG = load_config()

# Convenient accessors
APP_NAME = CONFIG.get("app", {}).get("name", "StudyMate")
APP_VERSION = CONFIG.get("app", {}).get("version", "0.1")
DEBUG = CONFIG.get("app", {}).get("debug", True)
HOST = CONFIG.get("server", {}).get("host", "0.0.0.0")
PORT = CONFIG.get("server", {}).get("port", 8000)

if _name_ == "_main_":
    # For quick debugging
    print("App Name:", APP_NAME)
    print("Version:", APP_VERSION)
    print("Debug Mode:", DEBUG)
    print("Server running at:", f"http://{HOST}:{PORT}")