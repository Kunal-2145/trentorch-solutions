from typing import Any

def describe_object(value: Any) -> dict:
    return {"type": type(value).__name__, "address": id(value)}


def same_object(var1_value: int | list[int], var2_value: int | list[int] | str) -> bool:
    return var1_value is var2_value


def chain_assign(original: list) -> dict:
    a = original
    b = a
    c = b
    return {
        "a": id(a),
        "b": id(b),
        "c": id(c),
        "original": id(original),
    }
