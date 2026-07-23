from typing import Any


def clean_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def to_float(value):
    try:
        return float(str(value).replace(",", ""))
    except Exception:
        return 0.0