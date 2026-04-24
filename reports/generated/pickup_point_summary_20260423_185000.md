# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_185000`
- Валидных заказов: `173`
- Невалидных заказов: `7`
- Совокупная выручка: `1674867.52`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-202` (Saint Petersburg, Primorsky) с показателем `375055.74`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-201` и составляет `0.6176`.
3. Доля брака на этапе валидации: `0.0389`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 22 | 268202.87 | 0.3636 |
| PUP-102 | Moscow | 20 | 169180.97 | 0.35 |
| PUP-201 | Saint Petersburg | 34 | 301888.76 | 0.6176 |
| PUP-202 | Saint Petersburg | 37 | 375055.74 | 0.4595 |
| PUP-301 | Kazan | 31 | 312509.18 | 0.4839 |
| PUP-302 | Kazan | 29 | 248030.0 | 0.3448 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_185000-0039,PUP-201,returned,promised_ready_at must be greater than created_at
ORD-20260423_185000-0081,PUP-202,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_185000-0094,PUP-101,picked_up,customer_rating must be between 1 and 5
ORD-20260423_185000-0104,PUP-101,picked_up,customer_rating must be between 1 and 5
ORD-20260423_185000-0135,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_185000-0152,PUP-202,awaiting_pickup,order_value must be positive
ORD-20260423_185000-0178,PUP-301,picked_up,order_value must be positive
```