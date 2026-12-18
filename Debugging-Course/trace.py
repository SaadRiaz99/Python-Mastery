import json
import pathlib as pl

class ConfigError(Exception):
    pass

def load_config(path: str | pl.Path) -> dict:
    p = pl.Path(path)
    try:
        raw = p.read_text(encoding="utf-8")
        return json.loads(raw)
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(f"Failed to load config from {p}") from exc

# print(load_config("config.json"))


def parse_port(raw_value: str) -> int:
    try:
        port = int(raw_value)
        if not (1 <= port <= 65535):
            raise ValueError("Port out of range")
        return port
    except ValueError:
        raise RuntimeError("Invalid port")

# print(parse_port("abc"))


class PortValidationError(ValueError):
    """Raised when a network port string is malformed or out of range."""

def parse_port(raw_value: str) -> int:
    try:
        port = int(raw_value)
    except ValueError as exc:
        raise PortValidationError(f"Port must be an integer, got {raw_value!r}") from exc

    if not (1 <= port <= 65535):
        raise PortValidationError(f"Port out of range (1-65535): {port}")

    return port

print(parse_port("abc"))