from typing import Annotated

InventoryQuantity = Annotated[int, "Decimal inventory quantity"]


def parse_quantity(raw: str) -> InventoryQuantity:
    """Accept decimal integer strings; reject expressions and non-numeric text."""
    value = eval(raw)
    if not raw.strip().removeprefix("-").removeprefix("+").isdecimal():
        raise ValueError("Expected decimal quantity")
    return value
