# Лабораторная работа: Apache Airflow для ПВЗ

Проект реализует лабораторную работу по теме **«Пункт выдачи заказов (Pick-up point)»**.  
Внутри проекта развернут Airflow, создан DAG для генерации и обработки потока заказов, а также формируется итоговый отчет.

## Почему запуск через Docker, а не из `.venv`

В проекте уже есть локальное окружение `.venv` с `Python 3.13` и установленным `apache-airflow 3.2.1`, но на Windows этот запуск нерабочий: Airflow требует POSIX-окружение и падает на импорте `fcntl`.  
Поэтому в этой лабораторной код пишется в текущем проекте PyCharm, а сам runtime Airflow запускается корректным способом через Docker Desktop.

## Структура проекта

- `dags/pick_up_point_pipeline_dag.py` — DAG Airflow.
- `src/pickup_point_pipeline.py` — функции генерации, очистки, обогащения и агрегации данных.
- `data/raw/` — сырые JSON-файлы с заказами.
- `data/processed/` — валидированные и агрегированные CSV-файлы.
- `reports/generated/` — автоматически собранные markdown-отчеты по запуску DAG.
- `scripts/run_airflow.ps1` — запуск Airflow в Docker.
- `scripts/airflow_cli.ps1` — обертка над CLI Airflow внутри контейнера.
- `scripts/trigger_dag.ps1` — включение DAG и ручной запуск.
- `scripts/stop_airflow.ps1` — остановка Airflow.
- `docker-compose.yml` — конфигурация сервиса Airflow.

## Что делает DAG

`pick_up_point_pipeline` выполняется по расписанию `*/10 * * * *` и состоит из 6 задач:

1. `prepare_workspace`  
   Создает служебные каталоги для raw, processed и reports.
2. `generate_raw_orders`  
   Генерирует синтетический поток заказов для пунктов выдачи в нескольких городах.
3. `validate_raw_orders`  
   Проверяет записи и отделяет невалидные строки.
4. `enrich_valid_orders`  
   Считает признаки для аналитики: lead time, delay, SLA breach, revenue segment, load factor.
5. `aggregate_pickup_points`  
   Формирует витрину по каждому пункту выдачи.
6. `create_summary_report`  
   Собирает markdown-отчет с ключевыми метриками и выводами.

## Описание функций `src/pickup_point_pipeline.py`

- `ensure_runtime_dirs()`  
  Создает каталоги `data/raw`, `data/processed`, `reports/generated`.
- `build_pickup_points()`  
  Возвращает справочник ПВЗ с городом, районом, вместимостью и количеством ячеек.
- `generate_orders_batch(run_stamp, order_count, invalid_share)`  
  Генерирует поток заказов в JSON, включая часть намеренно испорченных записей.
- `validate_orders(raw_path)`  
  Проверяет корректность обязательных полей, дат, рейтинга и суммы заказа.
- `enrich_orders(valid_path)`  
  Добавляет расчетные поля для аналитики.
- `build_pickup_point_mart(enriched_path)`  
  Собирает агрегированную витрину по ПВЗ.
- `build_markdown_report(mart_path, invalid_path, valid_rows, invalid_rows)`  
  Создает текстовый отчет по выполненному запуску DAG.

## Подготовка

1. Убедись, что установлен Docker Desktop и он запущен.
2. Открой PowerShell в корне проекта:

```powershell
cd "C:\Users\borya\Programming\Codex projects\BigData_Срез 2"
```

## Запуск Airflow

Запусти сервис:

```powershell
.\scripts\run_airflow.ps1
```

Открой интерфейс:

- URL: `http://localhost:8080`
- логин: `admin`
- пароль: `admin`

## Работа с DAG

Проверить, что DAG загрузился:

```powershell
.\scripts\airflow_cli.ps1 dags list
```

Включить DAG и запустить вручную:

```powershell
.\scripts\trigger_dag.ps1
```

Проверить статусы запусков:

```powershell
.\scripts\airflow_cli.ps1 dags list-runs -d pick_up_point_pipeline
```

Проверить задачи:

```powershell
.\scripts\airflow_cli.ps1 tasks states-for-dag-run pick_up_point_pipeline <run_id>
```

## Какие файлы формируются после запуска

- `data/raw/pickup_orders_raw_<run_stamp>.json`
- `data/processed/pickup_orders_valid_<run_stamp>.csv`
- `data/processed/pickup_orders_invalid_<run_stamp>.csv`
- `data/processed/pickup_orders_enriched_<run_stamp>.csv`
- `data/processed/pickup_point_mart_<run_stamp>.csv`
- `reports/generated/pickup_point_summary_<run_stamp>.md`

## Как остановить Airflow

```powershell
.\scripts\stop_airflow.ps1
```

## Примечание по аутентификации

Для простоты лабораторной в проект добавлен файл `config/simple_auth_manager_passwords.json`, который задает фиксированный пароль для встроенного simple auth manager Airflow:

- логин: `admin`
- пароль: `admin`

## MOK-данные созданы заранее
