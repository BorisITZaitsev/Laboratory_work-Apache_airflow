# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_201000`
- Валидных заказов: `168`
- Невалидных заказов: `12`
- Совокупная выручка: `1615462.41`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-202` (Saint Petersburg, Primorsky) с показателем `327671.42`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-102` и составляет `0.5769`.
3. Доля брака на этапе валидации: `0.0667`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 24 | 251141.29 | 0.5417 |
| PUP-102 | Moscow | 26 | 233210.44 | 0.5769 |
| PUP-201 | Saint Petersburg | 28 | 247185.23 | 0.5 |
| PUP-202 | Saint Petersburg | 36 | 327671.42 | 0.5556 |
| PUP-301 | Kazan | 27 | 249299.0 | 0.4444 |
| PUP-302 | Kazan | 27 | 306955.03 | 0.5556 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_201000-0019,PUP-302,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_201000-0023,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_201000-0024,PUP-102,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0032,PUP-301,picked_up,order_value must be positive
ORD-20260423_201000-0033,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0043,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0058,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_201000-0059,PUP-101,picked_up,order_value must be positive
ORD-20260423_201000-0157,PUP-102,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0165,PUP-202,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0167,PUP-102,picked_up,customer_rating must be between 1 and 5
ORD-20260423_201000-0170,PUP-202,picked_up,order_value must be positive
```