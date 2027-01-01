def meal_values(estimate: dict) -> tuple[list, float]:
    """Return the (items, total) to store, taken from an estimate."""
    return estimate["items"], estimate["protein_g"]
