def estimate_meal(text: str) -> dict:
    """Fake estimate. Replaced by a real call to nutrition-ai in ticket 3.7."""
    items = [{"food": "unknown food", "quantity": "1 portion", "protein_g": 20}]
    return {"items": items, "protein_g": 20}
