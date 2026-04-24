# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_171000`
- Валидных заказов: `166`
- Невалидных заказов: `14`
- Совокупная выручка: `1615775.06`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-202` (Saint Petersburg, Primorsky) с показателем `296430.09`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-301` и составляет `0.6923`.
3. Доля брака на этапе валидации: `0.0778`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 22 | 215521.76 | 0.5909 |
| PUP-102 | Moscow | 28 | 262241.99 | 0.6071 |
| PUP-201 | Saint Petersburg | 31 | 262005.52 | 0.4516 |
| PUP-202 | Saint Petersburg | 30 | 296430.09 | 0.4667 |
| PUP-301 | Kazan | 26 | 288087.54 | 0.6923 |
| PUP-302 | Kazan | 29 | 291488.16 | 0.4828 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_171000-0015,PUP-301,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_171000-0032,,picked_up,pickup_point_id is empty
ORD-20260423_171000-0039,PUP-202,cancelled,customer_rating must be between 1 and 5
ORD-20260423_171000-0040,PUP-302,awaiting_pickup,order_value must be positive
ORD-20260423_171000-0066,PUP-301,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_171000-0074,PUP-201,awaiting_pickup,order_value must be positive
ORD-20260423_171000-0097,PUP-301,cancelled,customer_rating must be between 1 and 5
ORD-20260423_171000-0112,PUP-202,picked_up,customer_rating must be between 1 and 5
ORD-20260423_171000-0124,PUP-101,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_171000-0126,PUP-202,cancelled,promised_ready_at must be greater than created_at
ORD-20260423_171000-0127,PUP-302,picked_up,order_value must be positive
ORD-20260423_171000-0151,,picked_up,pickup_point_id is empty
ORD-20260423_171000-0152,,returned,pickup_point_id is empty
ORD-20260423_171000-0154,PUP-102,returned,promised_ready_at must be greater than created_at
```