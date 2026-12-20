"""Общие фикстуры и настройка пути для тестов."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

@pytest.fixture
def sample_ingredients():
    """Тестовый список ингредиентов."""
    return ["помидорки", "курица", "картошка", "морковка"]

@pytest.fixture
def single_ingredient():
    """Один ингредиент для граничных случаев."""
    return ["курица"]
