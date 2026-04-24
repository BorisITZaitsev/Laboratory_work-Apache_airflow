# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_220000`
- Валидных заказов: `168`
- Невалидных заказов: `12`
- Совокупная выручка: `1576808.04`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-201` (Saint Petersburg, Nevsky) с показателем `313673.45`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-202` и составляет `0.6333`.
3. Доля брака на этапе валидации: `0.0667`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 29 | 236212.78 | 0.5862 |
| PUP-102 | Moscow | 17 | 175809.5 | 0.5294 |
| PUP-201 | Saint Petersburg | 34 | 313673.45 | 0.6176 |
| PUP-202 | Saint Petersburg | 30 | 286171.27 | 0.6333 |
| PUP-301 | Kazan | 26 | 259483.27 | 0.4231 |
| PUP-302 | Kazan | 32 | 305457.77 | 0.5 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_220000-0009,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_220000-0042,PUP-101,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_220000-0044,,returned,pickup_point_id is empty
ORD-20260423_220000-0059,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_220000-0083,PUP-101,returned,promised_ready_at must be greater than created_at
ORD-20260423_220000-0090,PUP-102,picked_up,order_value must be positive
ORD-20260423_220000-0095,,picked_up,pickup_point_id is empty
ORD-20260423_220000-0098,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_220000-0103,PUP-201,returned,promised_ready_at must be greater than created_at
ORD-20260423_220000-0108,PUP-101,awaiting_pickup,order_value must be positive
ORD-20260423_220000-0140,,returned,pickup_point_id is empty
ORD-20260423_220000-0158,,awaiting_pickup,pickup_point_id is empty
```