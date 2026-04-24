# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_215000`
- Валидных заказов: `171`
- Невалидных заказов: `9`
- Совокупная выручка: `1599165.23`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-202` (Saint Petersburg, Primorsky) с показателем `372680.64`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-302` и составляет `0.5882`.
3. Доля брака на этапе валидации: `0.05`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 23 | 256169.5 | 0.3043 |
| PUP-102 | Moscow | 22 | 228878.84 | 0.4545 |
| PUP-201 | Saint Petersburg | 37 | 333509.75 | 0.4595 |
| PUP-202 | Saint Petersburg | 41 | 372680.64 | 0.3659 |
| PUP-301 | Kazan | 31 | 262000.23 | 0.4839 |
| PUP-302 | Kazan | 17 | 145926.27 | 0.5882 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_215000-0001,,picked_up,pickup_point_id is empty
ORD-20260423_215000-0012,PUP-101,awaiting_pickup,order_value must be positive
ORD-20260423_215000-0019,,picked_up,pickup_point_id is empty
ORD-20260423_215000-0023,,picked_up,pickup_point_id is empty
ORD-20260423_215000-0026,PUP-201,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_215000-0062,PUP-202,cancelled,customer_rating must be between 1 and 5
ORD-20260423_215000-0081,PUP-301,returned,promised_ready_at must be greater than created_at
ORD-20260423_215000-0129,,cancelled,pickup_point_id is empty
ORD-20260423_215000-0163,PUP-201,picked_up,order_value must be positive
```