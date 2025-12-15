from dataclasses import is_dataclass, asdict
from typing import Any

def to_dict(obj: Any):
    if is_dataclass(obj):
        return {k: to_dict(v) for k, v in asdict(obj).items()}

    if isinstance(obj, list):
        return [to_dict(item) for item in obj]

    if isinstance(obj, dict):
        return {k: to_dict(v) for k, v in obj.items()}

    if hasattr(obj, "__dict__"):
        return {k: to_dict(v) for k, v in obj.__dict__.items()}

    return obj
