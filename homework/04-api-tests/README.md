# ДЗ 4. API-тесты

Python, pytest, requests, JSON Schema, Allure. Тестируется Pizza Delivery, версия `a43ef6f79f6fcbb27b6710fd61cfa756ee4ee2d0`.

## Запуск

Нужны Git, Docker Compose и Python 3.12+.

```bash
mkdir -p .sut
git clone --no-checkout https://github.com/NZRV-88/TestProject.git .sut/TestProject
git -C .sut/TestProject checkout --detach a43ef6f79f6fcbb27b6710fd61cfa756ee4ee2d0
docker compose -p pizza-api-tests up -d --build

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
curl -fsS --retry 30 --retry-connrefused http://localhost:8080/orders
python -m pytest -v
```

Остановить стенд и удалить тестовую БД: `docker compose -p pizza-api-tests down --volumes --remove-orphans`.

Тесты проверяют заказы, статусы, отмену, удаление и доставку, включая ошибки API и JSON Schema.

[Скриншот Allure](docs/allure-overview.png). Новый отчет требует Node.js и Java:

```bash
npx --yes allure-commandline@2.46.2 generate allure-results --clean -o allure-report
npx --yes allure-commandline@2.46.2 open allure-report
```
