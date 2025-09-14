import yaml
import os

class ConfigLoader:
    def __init__(self, config_path: str = "config/cfg.yaml"):
        self.config_path = config_path
        self.config = self.load_config()
        
    def __getitem__(self, key):
        return self.config[key]

    def load_config(self) -> dict:
        with open(self.config_path, "r") as file:
            config = yaml.safe_load(file)
        # print(config)
        return config