# Домашнее задание 6. Нагрузочный тест QuickPizza

[Отчет](REPORT.md) · [HTML-отчет k6](capacity_report.html)

Нужны Docker и k6 1.6.1. Команды запускайте из этой папки в Bash.

```bash
image=ghcr.io/grafana/quickpizza-local@sha256:43c33138705e78ec26a0f057e0e6144663ddb7a82a66bb7a0083245965a70244
docker run --rm -d --name quickpizza-hw06 -p 127.0.0.1:3333:3333 \
  --cpus=0.5 --memory=512m --memory-swap=512m "$image"

curl -fsS --retry 5 --retry-all-errors http://127.0.0.1:3333/api/quotes
k6 run --vus 5 --duration 15s smoke.js
```

Во втором терминале запустите `docker stats quickpizza-hw06`, затем выполните capacity-тест:

```bash
K6_WEB_DASHBOARD=true \
K6_WEB_DASHBOARD_EXPORT=capacity_report.html \
k6 run capacity_test.js
```

На последних ступенях нагрузка превышает SLO — это показывает предел стенда. Остановите его командой `docker stop quickpizza-hw06`.
