# Отчет по лабораторной работе

## Тема

Разработка системы обработки потоковых данных средствами Apache Airflow на примере **пункта выдачи заказов (Pick-up point)**.

## Цель работы

Научиться:

1. Разворачивать Apache Airflow.
2. Создавать DAG для обработки данных.
3. Запускать DAG и ставить его на расписание.

## Использованное окружение

- ОС: Windows
- IDE: PyCharm
- Python в проекте: `3.13.3`
- Apache Airflow в `.venv`: `3.2.1`
- Рабочий runtime Airflow: Docker Desktop + образ `apache/airflow:3.2.1-python3.12`
- Доступ в UI Airflow: `admin / admin`

## Почему выбран Docker

Попытка запуска Airflow напрямую из Windows-окружения `.venv` завершилась ошибкой `ModuleNotFoundError: No module named 'fcntl'`.  
Это связано с тем, что Airflow для реального запуска требует POSIX-совместимую среду. Поэтому для корректного выполнения лабораторной Airflow был развернут в Docker.

## Сценарий обработки данных

Пайплайн моделирует работу сети пунктов выдачи заказов:

- генерируется поток заказов;
- часть строк специально делается невалидной;
- данные проходят валидацию;
- валидные записи обогащаются производными метриками;
- строится витрина по пунктам выдачи;
- формируется итоговый markdown-отчет.

## Состав DAG

`pick_up_point_pipeline` включает 6 задач:

1. `prepare_workspace`
2. `generate_raw_orders`
3. `validate_raw_orders`
4. `enrich_valid_orders`
5. `aggregate_pickup_points`
6. `create_summary_report`

## Расписание

DAG поставлен на расписание `каждые 10 минут` (`*/10 * * * *`).

## Проверка запуска Airflow

Airflow был запущен в Docker и проверен через web/API:

- URL интерфейса: `http://localhost:8080/login/`
- health endpoint Airflow 3: `http://localhost:8080/api/v2/monitor/health`
- статус сервисов: `healthy`

## Фактические запуски DAG

23 апреля 2026 года были подтверждены два успешных запуска:

1. Scheduled run: `scheduled__2026-04-23T16:40:00+00:00`
2. Manual run: `manual__20260423T1646_final`

В финальном manual run все 6 задач завершились со статусом `success`:

1. `prepare_workspace`
2. `generate_raw_orders`
3. `validate_raw_orders`
4. `enrich_valid_orders`
5. `aggregate_pickup_points`
6. `create_summary_report`

## Результаты финального запуска

По запуску `manual__20260423T1646_final` получены следующие показатели:

- сгенерировано заказов: `180`
- валидных заказов: `173`
- невалидных заказов: `7`
- совокупная выручка: `1 734 773.79`
- лидер по выручке: `PUP-101`
- максимальная доля SLA-нарушений: `PUP-202` (`0.6875`)

## Сформированные файлы

После выполнения DAG автоматически формируются:

- сырой JSON-файл заказов;
- CSV с валидными заказами;
- CSV с невалидными строками;
- CSV с обогащенными данными;
- агрегированная витрина по ПВЗ;
- итоговый markdown-отчет.

Примеры реально созданных файлов:

- `data/raw/pickup_orders_raw_manual__20260423T1646_final.json`
- `data/processed/pickup_orders_valid_manual__20260423T1646_final.csv`
- `data/processed/pickup_orders_invalid_manual__20260423T1646_final.csv`
- `data/processed/pickup_orders_enriched_manual__20260423T1646_final.csv`
- `data/processed/pickup_point_mart_manual__20260423T1646_final.csv`
- `reports/generated/pickup_point_summary_manual__20260423T1646_final.md`

## Вывод

В ходе лабораторной работы был развернут Apache Airflow, разработан DAG по тематике Pick-up point, настроено расписание, подтверждено успешное выполнение DAG в Airflow и подготовлена документация по запуску и структуре проекта.
