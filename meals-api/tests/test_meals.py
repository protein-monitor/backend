from app.estimator import estimate_meal
from app.meals import meal_values


def test_meal_values_come_from_the_estimate():
    estimate = estimate_meal("3 eggs and 200 g chicken breast")
    items, total = meal_values(estimate)
    assert items == estimate["items"]
    assert total == estimate["protein_g"]
