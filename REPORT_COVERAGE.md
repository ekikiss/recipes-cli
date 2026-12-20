Name                                          Stmts   Miss  Cover
-----------------------------------------------------------------
src/recipescli/__init__.py                        7      0   100%
src/recipescli/analyzers/__init__.py              2      0   100%
src/recipescli/analyzers/recipe_analyzer.py      15      0   100%
src/recipescli/decorators/__init__.py             2      0   100%
src/recipescli/decorators/wrappers.py            38      1    97%
src/recipescli/factories/__init__.py              2      0   100%
src/recipescli/factories/operations.py           25      0   100%
src/recipescli/logger.py                         19     16    16%
src/recipescli/pipeline/__init__.py               2      0   100%
src/recipescli/pipeline/cooking_pipeline.py      16      0   100%
tests/__init__.py                                 0      0   100%
tests/conftest.py                                10      0   100%
tests/test_analyzers.py                          15      0   100%
tests/test_decorators.py                         51      1    98%
tests/test_edge_cases.py                         19      0   100%
tests/test_factories.py                          26      0   100%
tests/test_pipeline.py                           14      0   100%
-----------------------------------------------------------------
TOTAL                                           263     18    93%

## Анализ покрытия

- `factories/operations.py` — 100% (тесты фабрик).
- `decorators/wrappers.py` — 97% (тесты декораторов).
- `analyzers/recipe_analyzer.py` — 100% (тесты Recipe).
- `pipeline/cooking_pipeline.py` — 100% (тесты CookingPipeline).
- `logger.py` — 16% (настройка логирования; можно добавить тесты через caplog/временный файл).
- `tests/` — 98–100%.

### Рекомендации
- Для повышения покрытия `logger.py` добавить тест на `setup_logging` (создаёт файл, уровни DEBUG/INFO).
- В целом покрытие 93% ≥ 70%, требование выполнено.
