# ДЗ 5. Web-тесты

Python, pytest, Playwright. [UI Testing Playground](https://www.uitestingplayground.com/home): Text Input (текст кнопки), AJAX Data (загрузка данных), Sample App (вход и выход). Страницы в `pages/` используют Page Object Model, тесты лежат в `tests/`.

## Запуск

Нужны Python 3.12+ и доступ к сайту.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v --browser chromium
```

Адрес сайта задается переменной `BASE_URL`.
