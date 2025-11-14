from __future__ import annotations

from pathlib import Path
from dataclasses import dataclass

import yaml


class ConfigError(Exception):
    pass


@dataclass
class Config:
    site_config: SiteConfig

    @classmethod
    def create(cls, loader, node) -> Config:
        map = loader.construct_mapping(node)
        return Config(**map)

    @classmethod
    def parse(cls, config: str) -> Config:
        path = Path(config)
        if not path.is_file():
            raise ConfigError(f'Invalid config file path: {path}')

        with path.open() as f:
            instance = yaml.safe_load(f)

        return instance

@dataclass
class SiteConfig:
    email: str
    password: str

    @classmethod
    def create(cls, loader, node) -> SiteConfig:
        map = loader.construct_mapping(node)
        return SiteConfig(**map)


# Register the constructor with SafeLoader
yaml.SafeLoader.add_constructor('!Config', Config.create)
yaml.SafeLoader.add_constructor('!SiteConfig', SiteConfig.create)