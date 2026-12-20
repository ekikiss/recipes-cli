"""Граничные случаи и обработка исключений (Closure_3)."""
import json
import pytest

from recipescli.factories import create_slicer, create_marinator
from recipescli.analyzers import Recipe

def test_empty_input_returns_empty():
    """Пустой список на входе — пустой результат."""
    assert create_slicer(5.0)([]) == []

def test_single_element_works():
    """Один элемент обрабатывается корректно."""
    assert create_slicer(5.0)(["курица"]) == ["курица_sliced_5.0mm"]

def test_all_elements_pass_filter():
    """Если все элементы проходят — размер не меняется."""
    data = ["курица", "лук"]
    result = create_marinator("соевый соус")(data)
    assert len(result) == len(data)

def test_invalid_json_raises():
    """Битый JSON вызывает JSONDecodeError."""
    with pytest.raises(json.JSONDecodeError):
        json.loads("{ битый json")

def test_recipe_with_empty_list():
    """Recipe с пустым списком: len == 0, str не падает."""
    recipe = Recipe([])
    assert len(recipe) == 0
    assert "Recipe" in str(recipe)
