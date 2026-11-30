# Домашнее задание 5. Web-автотесты

Python, pytest, Playwright и Allure. Проверяю три задачи на [UI Testing Playground](http://www.uitestingplayground.com/home).

| Задача | Проверки |
| --- | --- |
| [Text Input](http://www.uitestingplayground.com/textinput) | Изменение имени кнопки, кириллица, повторный ввод |
| [AJAX Data](http://www.uitestingplayground.com/ajax) | Индикатор загрузки, ожидание данных, нажатие на появившийся текст |
| [Sample App](http://www.uitestingplayground.com/sampleapp) | Успешный вход, неверные и пустые данные, выход |

Паттерны: **Page Object Model** (`pages/`) и **Dependency Injection** через pytest-фикстуры.
Настройки находятся в `config/`, тестовые данные в `data/`, проверки в `tests/`.
Для каждого теста Playwright создает отдельный контекст браузера.

Результат: **11 passed**.

## Запуск

Нужны Python 3.12+ и доступ к сайту. Для Allure: Node.js 22+ и Java 17+.

```bash
git clone https://github.com/E1D3ab10/software-testing-and-qa.git
cd software-testing-and-qa/homework/05-web-tests
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

В Windows: `py -3 -m venv .venv`, затем `.\.venv\Scripts\Activate.ps1`.
На Linux при нехватке библиотек: `python -m playwright install --with-deps chromium`.
Для запуска с окном браузера добавьте `--headed`. Другой адрес задайте через `BASE_URL`.

## Allure

```bash
npm ci
npm run report
npm run report:open
```

В отчете есть шаги и скриншоты тестов. При падении в `test-results/` остается trace Playwright.
[Скриншот Allure](docs/allure-overview.png) · [HTML-отчет](docs/allure-report.html) · [Результат прогона](docs/pytest-output.txt).

В [CI](../../.github/workflows/hw5-web-tests.yml) настроил запуск Chromium и сохранение отчета в артефакте `web-test-report`.
