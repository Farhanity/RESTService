# REPORT — MathService

Итоговый проект по дисциплине «DevOps». MathService выполняет арифметические операции и расчёт описательной статистики. Проект реализован командой из двух человек.

## 1. Исходный код в Git

- [Репозиторий Farhanity/RESTService](https://github.com/Farhanity/RESTService).
- [История коммитов](https://github.com/Farhanity/RESTService/commits/main/) и [Pull Requests](https://github.com/Farhanity/RESTService/pulls?q=is%3Apr+is%3Amerged).

Приложение написано на Python с использованием FastAPI. Изменения разрабатывались в отдельных ветках и объединялись с `main` через Pull Requests.

## 2. Работа с секретами

- [`.gitignore`](.gitignore).
- [Настройки GitHub Actions — Secrets](https://github.com/Farhanity/RESTService/settings/secrets/actions) (доступ для участников репозитория).
- [Скриншот настроек Secrets](docs/evidence/github_secrets.webp).

Для публикации в GHCR используется встроенный `GITHUB_TOKEN`, доступный workflow через `secrets.GITHUB_TOKEN`. Отдельных repository secrets нет.
## 3. Документация и запуск

- [Описание приложения и локальный запуск](README.md#локальный-запуск).
- [Запуск через Docker Compose](README.md#запуск-через-docker-compose).

## 4. Проверка HTTP-эндпоинтов

[Примеры HTTP-запросов и ожидаемые ответы в README](README.md#примеры-http-запросов). Команды для Bash после запуска сервиса:

```bash
curl -fsS http://localhost:8000/health
```

Ожидаемый ответ — HTTP 200 и `{"status":"ok"}`.

```bash
curl -fsS -X POST http://localhost:8000/calculator \
  -H 'Content-Type: application/json' \
  -d '{"a":2,"b":3,"operation":"power"}'
```

Ожидаемый ответ — HTTP 200 и `{"result":8.0}`.

[Swagger UI](http://localhost:8000/docs) доступен после запуска сервиса.

## 5. CI

- [История запусков GitHub Actions](https://github.com/Farhanity/RESTService/actions).
- [Конфигурация workflow](.github/workflows/ci.yml).
- [Коммит с намеренно сломанным тестом](https://github.com/Farhanity/RESTService/commit/ac908cd514996e68f278fc4b140875ab79bc283a) и [коммит с восстановлением теста](https://github.com/Farhanity/RESTService/commit/c6d3d79).

При `push` и `pull_request` GitHub Actions на Python 3.12 выполняет Pytest и Ruff. После успешных проверок собирается Docker-образ, запускается контейнер и проверяется `/health`. При ошибке теста или статического анализа последующее задание сборки не выполняется. При успешном `push` в `main` образ публикуется в GHCR.

В локальном окружении при итоговой проверке все 40 тестов прошли (`40 passed`), `ruff check` и `ruff format --check` завершились успешно. Тесты доступны в [`tests/`](tests/).

## 6. Статический анализ

- [Конфигурация Ruff в `pyproject.toml`](pyproject.toml).
- [Pull Request #3 — CI и Ruff](https://github.com/Farhanity/RESTService/pull/3).

Проверки включают стиль, ошибки, сортировку импортов и дополнительные правила Ruff. Результат локальной проверки:

```text
All checks passed!
11 files already formatted
```

## 7. Запуск через Docker Compose

- [Dockerfile](Dockerfile).
- [docker-compose.yml](docker-compose.yml).
- [Инструкция в README](README.md#запуск-через-docker-compose).

```bash
docker compose up -d --build
docker compose ps
```

Compose поднимает MathService, Prometheus и Grafana. Для остановки используется `docker compose down`. Конфигурация `docker compose config --quiet` прошла проверку.

## 8. Версионирование и публикация Docker-образа

- [Пакеты владельца репозитория (GHCR)](https://github.com/Farhanity?tab=packages).
- [Pull Request #5 — сборка и автоматическая публикация](https://github.com/Farhanity/RESTService/pull/5).
- [Коммит, соответствующий опубликованному тегу](https://github.com/Farhanity/RESTService/commit/5a79625a7ed243439090addeb700eb8af439fdc7).

Имя образа — `ghcr.io/farhanity/mathservice`. При публикации присваиваются теги `latest` и `sha-<полный SHA коммита>`. Для проверки можно загрузить образ по конкретному тегу и запустить его:

```bash
docker pull ghcr.io/farhanity/mathservice:sha-5a79625a7ed243439090addeb700eb8af439fdc7
docker run --rm -p 8001:8000 ghcr.io/farhanity/mathservice:sha-5a79625a7ed243439090addeb700eb8af439fdc7
```

В другом терминале выполните `curl -fsS http://localhost:8001/health`. Ожидается HTTP 200 и `{"status":"ok"}`. Порт 8001 выбран, чтобы не конфликтовать с запущенным Compose.

## 9. Мониторинг

- [Инструментализация FastAPI](app/main.py).
- [Конфигурация Prometheus](monitoring/prometheus.yml).
- [Конфигурация и дашборды Grafana](monitoring/grafana/).
- [Дашборд MathService (JSON)](monitoring/grafana/dashboards/mathservice.json).
- [Скриншот работающего дашборда](docs/evidence/grafana_test.webp).

Prometheus опрашивает `/metrics` каждые 5 секунд. Grafana автоматически загружает источник данных и дашборд. На предоставленном скриншоте видно состояние `UP`, счётчик 26 932 запросов, графики RPS, средней задержки, P95 и доли серверных ошибок (0% на показанных участках).

После запуска Compose:

- [Prometheus Targets](http://localhost:9090/targets) — цель `mathservice` в состоянии `UP`.
- [Grafana](http://localhost:3000/dashboards) — открыть дашборд MathService.

## 10. Нагрузочное тестирование

- [Сценарий Locust](load_tests/locustfile.py).
- [Параметры, инструкции и анализ](load_tests/README.md).
- [Все HTML и CSV-отчёты](load_tests/results/).

Смешанная нагрузка включает `POST /calculator` и `POST /calculate/statistics` с весами 3:1. Проверяются HTTP-статус и математическая корректность ответов. Финальные прогоны проводились в режиме `load` с паузами 1–2 секунды, длительность каждого около 125 секунд.

| Пользователи | Добавление пользователей/с | Запросы | Ошибки | Средний RPS | Среднее, мс | P95, мс | P99, мс | Отчёт |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10 | 2 | 795 | 0 | 6,39 | 46,48 | 50 | 52 | [HTML](load_tests/results/load_10.html) · [CSV](load_tests/results/load_10_stats.csv) |
| 100 | 20 | 7 948 | 0 | 63,78 | 50,63 | 59 | 78 | [HTML](load_tests/results/load_100.html) · [CSV](load_tests/results/load_100_stats.csv) |
| 500 | 100 | 39 674 | 0 | 318,10 | 51,36 | 59 | 110 | [HTML](load_tests/results/load_500.html) · [CSV](load_tests/results/load_500_stats.csv) |

За три прогона обработано **48 417 запросов без ошибок**. В режиме с паузами RPS вырос примерно в 49,8 раза при увеличении числа пользователей в 50 раз. P95 на максимальной исследованной нагрузке составил 59 мс. P99 увеличился до 110 мс, что указывает на рост задержки части запросов.

Locust и сервис работали на одном компьютере. На каждом уровне нагрузки выполнен один прогон. Предельная пропускная способность сервиса не установлена. Скриншот Grafana подтверждает наблюдение метрик при работе сервиса, а точные численные результаты финальных прогонов приведены в CSV.

## Демонстрация DevOps-процесса

1. Показать историю CI и образ GHCR с тегом коммита.
2. Запустить весь стек через Compose.
3. Выполнить HTTP-запросы из раздела 4.
4. Проверить цель Prometheus и открыть дашборд Grafana.
5. Запустить Locust и показать изменение метрик, результаты сохранённых экспериментов.
