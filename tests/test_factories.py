"""Тесты для фабрик преобразователей (Closure_3)."""
import pytest

from recipescli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)

def test_slicer_returns_sliced_names(sample_ingredients):
    """Нарезка добавляет _sliced_<толщина>mm к каждому ингредиенту."""
    result = create_slicer(5.0)(sample_ingredients)
    assert result == [
        "помидорки_sliced_5.0mm",
        "курица_sliced_5.0mm",
        "картошка_sliced_5.0mm",
        "морковка_sliced_5.0mm",
    ]

def test_marinator_adds_sauce(sample_ingredients):
    """Маринад добавляет _in_<соус> к каждому ингредиенту."""
    result = create_marinator("соевый соус")(sample_ingredients)
    assert result[0] == "помидорки_in_соевый соус"
    assert result[1] == "курица_in_соевый соус"

def test_heater_adds_temperature(sample_ingredients):
    """Нагрев добавляет _heated_<температура>C."""
    result = create_heater(180)(sample_ingredients)
    assert result[0] == "помидорки_heated_180C"

def test_slicer_empty_input_returns_empty():
    """Пустой список на входе — пустой результат, не падает."""
    assert create_slicer(2.0)([]) == []

@pytest.mark.parametrize("thickness, expected", [
    (1.0, "курица_sliced_1.0mm"),
    (5.0, "курица_sliced_5.0mm"),
    (10.0, "курица_sliced_10.0mm"),
])
def test_slicer_parametrized(thickness, expected):
    """Нарезка с разной толщиной даёт разный результат."""
    assert create_slicer(thickness)(["курица"]) == [expected]

def test_pipeline_applies_operations_in_order(single_ingredient):
    """Конвейер применяет операции последовательно слева направо."""
    pipeline = create_pipeline([
        create_slicer(2.0),
        create_marinator("соевый соус"),
        create_heater(180),
    ])
    result = pipeline(single_ingredient)
    assert result == ["курица_sliced_2.0mm_in_соевый соус_heated_180C"]

def test_factories_are_independent():
    """Две фабрики с разными параметрами не влияют друг на друга."""
    f1 = create_slicer(2.0)
    f2 = create_slicer(5.0)
    assert f1(["морковь"]) == ["морковь_sliced_2.0mm"]
    assert f2(["морковь"]) == ["морковь_sliced_5.0mm"]
