from app.estimator import estimate_meal


def test_result_has_a_list_of_items():
    result = estimate_meal("3 eggs")
    assert isinstance(result["items"], list)
    assert len(result["items"]) > 0


def test_each_item_has_food_quantity_and_protein():
    result = estimate_meal("3 eggs")
    for item in result["items"]:
        assert "food" in item
        assert "quantity" in item
        assert "protein_g" in item


def test_total_equals_sum_of_items():
    result = estimate_meal("3 eggs")
    assert result["protein_g"] == sum(item["protein_g"] for item in result["items"])
