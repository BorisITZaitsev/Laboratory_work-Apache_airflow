# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_175000`
- Валидных заказов: `166`
- Невалидных заказов: `14`
- Совокупная выручка: `1657546.97`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-102` (Moscow, Sokol) с показателем `401648.52`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-201` и составляет `0.6522`.
3. Доля брака на этапе валидации: `0.0778`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 39 | 382372.72 | 0.5641 |
| PUP-102 | Moscow | 38 | 401648.52 | 0.3947 |
| PUP-201 | Saint Petersburg | 23 | 200460.93 | 0.6522 |
| PUP-202 | Saint Petersburg | 24 | 248088.34 | 0.4583 |
| PUP-301 | Kazan | 20 | 201100.36 | 0.5 |
| PUP-302 | Kazan | 22 | 223876.1 | 0.6364 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_175000-0002,PUP-302,awaiting_pickup,order_value must be positive
ORD-20260423_175000-0022,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_175000-0051,PUP-102,returned,promised_ready_at must be greater than created_at
ORD-20260423_175000-0064,PUP-302,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_175000-0065,PUP-302,picked_up,customer_rating must be between 1 and 5
ORD-20260423_175000-0068,,picked_up,pickup_point_id is empty
ORD-20260423_175000-0117,PUP-101,picked_up,order_value must be positive
ORD-20260423_175000-0121,,picked_up,pickup_point_id is empty
ORD-20260423_175000-0125,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_175000-0134,PUP-202,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_175000-0137,PUP-302,picked_up,customer_rating must be between 1 and 5
ORD-20260423_175000-0139,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_175000-0146,,picked_up,pickup_point_id is empty
ORD-20260423_175000-0160,,awaiting_pickup,pickup_point_id is empty
```