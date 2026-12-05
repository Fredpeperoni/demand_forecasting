# Прогноз спроса и пополнение запасов Walmart

[Ноутбук](notebooks/design_doc_values.ipynb) сравнивает среднее продаж за четыре предыдущих таких же дня недели с квантильным LightGBM. Срез M5 содержит 500 товаров Foods в 10 магазинах. Тест идёт с 28 марта по 24 апреля 2016 года.

WAPE снизился с 56,71% до 47,40%. В симуляции списаний, хранения и упущенной маржи экономия составила $5 022,44 за 28 дней. [Дизайн-документ](system-design-doc.pdf)

## Запуск

Нужен Python 3.12. На macOS установите OpenMP через `brew install libomp`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab notebooks/design_doc_values.ipynb
```

Выберите ядро Python из `.venv` и выполните **Run All**. Для запуска из терминала после установки зависимостей:

```bash
jupyter execute --inplace --timeout=900 notebooks/design_doc_values.ipynb
```

В `data/` лежат три CSV из M5: продажи, цены и календарь. Если файлов нет, выполните `python scripts/download_m5.py`. Первая ячейка также запускает загрузку при необходимости.
