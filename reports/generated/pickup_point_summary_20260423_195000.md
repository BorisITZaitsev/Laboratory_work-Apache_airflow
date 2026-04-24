# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_195000`
- Валидных заказов: `163`
- Невалидных заказов: `17`
- Совокупная выручка: `1561914.72`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-101` (Moscow, Tverskoy) с показателем `300795.8`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-302` и составляет `0.6`.
3. Доля брака на этапе валидации: `0.0944`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 34 | 300795.8 | 0.5 |
| PUP-102 | Moscow | 22 | 215378.48 | 0.4091 |
| PUP-201 | Saint Petersburg | 26 | 286092.72 | 0.4615 |
| PUP-202 | Saint Petersburg | 29 | 279146.85 | 0.5172 |
| PUP-301 | Kazan | 22 | 194233.25 | 0.4545 |
| PUP-302 | Kazan | 30 | 286267.62 | 0.6 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_195000-0008,PUP-301,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_195000-0015,,picked_up,pickup_point_id is empty
ORD-20260423_195000-0017,PUP-302,picked_up,customer_rating must be between 1 and 5
ORD-20260423_195000-0050,PUP-202,awaiting_pickup,order_value must be positive
ORD-20260423_195000-0059,PUP-201,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_195000-0073,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_195000-0082,PUP-101,picked_up,customer_rating must be between 1 and 5
ORD-20260423_195000-0087,PUP-302,picked_up,order_value must be positive
ORD-20260423_195000-0099,PUP-202,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_195000-0108,PUP-101,picked_up,order_value must be positive
ORD-20260423_195000-0111,PUP-202,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_195000-0115,PUP-201,returned,customer_rating must be between 1 and 5
ORD-20260423_195000-0116,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_195000-0122,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_195000-0127,,picked_up,pickup_point_id is empty
ORD-20260423_195000-0154,PUP-201,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_195000-0163,PUP-302,picked_up,customer_rating must be between 1 and 5
```