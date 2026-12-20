"""Тесты для класса CookingPipeline (Closure_3)."""
from recipescli.pipeline import CookingPipeline
from recipescli.factories import create_slicer, create_heater

def test_process_applies_operations(single_ingredient):
    """process() применяет операции последовательно."""
    pipeline = CookingPipeline([create_slicer(2.0), create_heater(180)])
    result = pipeline.process(single_ingredient)
    assert result == ["курица_sliced_2.0mm_heated_180C"]

def test_len_returns_operations_count():
    """__len__ возвращает количество операций."""
    ops = [create_slicer(2.0), create_heater(180)]
    pipeline = CookingPipeline(ops)
    assert len(pipeline) == 2

def test_iter_returns_operations():
    """__iter__ позволяет итерироваться по операциям."""
    ops = [create_slicer(2.0), create_heater(180)]
    pipeline = CookingPipeline(ops)
    assert list(pipeline) == ops
