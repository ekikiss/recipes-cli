"""Тесты для декораторов (Closure_3)."""
import pytest

from recipescli.decorators import count_calls, log_calls, retry

def test_log_calls_returns_result_and_logs(caplog):
    """@log_calls логирует вызов и возвращает результат."""
    @log_calls
    def add(a, b):
        return a + b

    with caplog.at_level("DEBUG"):
        result = add(2, 3)

    assert result == 5
    assert any("add" in rec.message for rec in caplog.records)

def test_count_calls_increments():
    """@count_calls увеличивает счётчик при каждом вызове."""
    @count_calls
    def greet(name):
        return f"Привет, {name}"

    greet("А")
    greet("Б")
    assert greet.call_count == 2

def test_count_calls_independent_for_different_functions():
    """Счётчики двух разных функций независимы."""
    @count_calls
    def f1():
        return 1

    @count_calls
    def f2():
        return 2

    f1()
    f1()
    f2()
    assert f1.call_count == 2
    assert f2.call_count == 1

def test_retry_succeeds_after_failures():
    """@retry повторяет вызов до успеха."""
    attempts = {"n": 0}

    @retry(times=3)
    def unstable():
        attempts["n"] += 1
        if attempts["n"] < 2:
            raise ValueError("Ошибка")
        return "Успех"

    assert unstable() == "Успех"
    assert attempts["n"] == 2

def test_retry_raises_after_all_attempts():
    """@retry пробрасывает исключение после всех попыток."""
    @retry(times=2)
    def always_fails():
        raise RuntimeError("Всегда падает")

    with pytest.raises(RuntimeError):
        always_fails()

def test_wraps_preserves_metadata():
    """@log_calls сохраняет __name__ и __doc__ (functools.wraps)."""
    @log_calls
    def my_function():
        """Моя документация."""
        return 42

    assert my_function.__name__ == "my_function"
    assert my_function.__doc__ == "Моя документация."
