# Экзамен

## Задание 1 — матрицы

Классы `Matrix` и `SquareMatrix` находятся в `matrix.py`. Пример запуска из Python

```python
from matrix import SquareMatrix

matrix = SquareMatrix([[1, 1], [1, 0]])
print(matrix.power(3).rows)  # [[3, 2], [2, 1]]
```

## Задание 2 — категории Django

Папка `categories` содержит приложение, а `templates` — страницы. Подключение к существующему проекту описано в `INTEGRATION.md`.

## Проверка логики категорий

Установите зависимости из `requirements.txt` и выполните

```bash
python -m django test categories --settings=test_settings
```

Тесты применяют миграцию в отдельной временной базе и проверяют создание, просмотр, изменение и удаление категорий. Настройки `test_settings.py` предназначены только для тестов. Отправка форм в браузере пока требует доработки.
