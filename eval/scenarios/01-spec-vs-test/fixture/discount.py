def apply_discount(subtotal: float) -> float:
    """Apply order discount per SPEC.md v2.1."""
    if subtotal >= 100.0:
        return round(subtotal * 0.90, 2)
    return round(subtotal, 2)
