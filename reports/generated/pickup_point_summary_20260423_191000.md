# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_191000`
- Валидных заказов: `169`
- Невалидных заказов: `11`
- Совокупная выручка: `1691866.89`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-302` (Kazan, Novo-Savinovsky) с показателем `400732.05`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-302` и составляет `0.6389`.
3. Доля брака на этапе валидации: `0.0611`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 31 | 271896.24 | 0.3871 |
| PUP-102 | Moscow | 22 | 219709.27 | 0.5909 |
| PUP-201 | Saint Petersburg | 25 | 236863.56 | 0.4 |
| PUP-202 | Saint Petersburg | 30 | 311245.64 | 0.5 |
| PUP-301 | Kazan | 25 | 251420.13 | 0.56 |
| PUP-302 | Kazan | 36 | 400732.05 | 0.6389 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_191000-0051,,returned,pickup_point_id is empty
ORD-20260423_191000-0057,PUP-301,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_191000-0060,PUP-102,picked_up,customer_rating must be between 1 and 5
ORD-20260423_191000-0067,PUP-101,returned,customer_rating must be between 1 and 5
ORD-20260423_191000-0092,PUP-301,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_191000-0098,,picked_up,pickup_point_id is empty
ORD-20260423_191000-0105,PUP-102,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_191000-0117,PUP-302,awaiting_pickup,order_value must be positive
ORD-20260423_191000-0151,PUP-202,picked_up,order_value must be positive
ORD-20260423_191000-0155,PUP-302,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_191000-0157,PUP-101,picked_up,order_value must be positive
```