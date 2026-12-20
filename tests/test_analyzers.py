"""Тесты для класса Recipe (Closure_3)."""
from recipescli.analyzers import Recipe
from recipescli.factories import create_slicer

def test_len_returns_count(sample_ingredients):
    """__len__ возвращает количество ингредиентов."""
    recipe = Recipe(sample_ingredients)
    assert len(recipe) == 4

def test_call_applies_operation_and_updates_history(sample_ingredients):
    """__call__ применяет операцию и обновляет историю."""
    recipe = Recipe(sample_ingredients)
    recipe(create_slicer(5.0))
    assert len(recipe) == 4
    assert recipe.history() == ["slice_5.0mm"]

def test_str_not_memory_address(sample_ingredients):
    """__str__ не выводит адрес в памяти."""
    recipe = Recipe(sample_ingredients)
    text = str(recipe)
    assert "object at" not in text
    assert "Recipe" in text
