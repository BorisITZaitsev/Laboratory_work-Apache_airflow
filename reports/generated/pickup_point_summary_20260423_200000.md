# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_200000`
- Валидных заказов: `161`
- Невалидных заказов: `19`
- Совокупная выручка: `1647056.96`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-102` (Moscow, Sokol) с показателем `336735.16`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-302` и составляет `0.6296`.
3. Доля брака на этапе валидации: `0.1056`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 19 | 154809.02 | 0.3684 |
| PUP-102 | Moscow | 31 | 336735.16 | 0.5806 |
| PUP-201 | Saint Petersburg | 30 | 314620.55 | 0.4333 |
| PUP-202 | Saint Petersburg | 26 | 290492.33 | 0.6154 |
| PUP-301 | Kazan | 28 | 278739.4 | 0.4286 |
| PUP-302 | Kazan | 27 | 271660.5 | 0.6296 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_200000-0004,PUP-302,returned,customer_rating must be between 1 and 5
ORD-20260423_200000-0010,PUP-101,cancelled,customer_rating must be between 1 and 5
ORD-20260423_200000-0012,PUP-201,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_200000-0015,,picked_up,pickup_point_id is empty
ORD-20260423_200000-0053,PUP-101,awaiting_pickup,order_value must be positive
ORD-20260423_200000-0054,PUP-202,picked_up,customer_rating must be between 1 and 5
ORD-20260423_200000-0060,PUP-201,picked_up,order_value must be positive
ORD-20260423_200000-0087,PUP-202,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_200000-0090,PUP-101,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_200000-0092,PUP-202,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_200000-0095,PUP-102,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_200000-0096,PUP-201,picked_up,customer_rating must be between 1 and 5
ORD-20260423_200000-0105,PUP-302,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_200000-0118,PUP-302,picked_up,customer_rating must be between 1 and 5
ORD-20260423_200000-0120,,picked_up,pickup_point_id is empty
ORD-20260423_200000-0123,PUP-302,returned,promised_ready_at must be greater than created_at
ORD-20260423_200000-0146,PUP-302,returned,order_value must be positive
ORD-20260423_200000-0167,PUP-201,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_200000-0172,,picked_up,pickup_point_id is empty
```