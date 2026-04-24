# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_230000`
- Валидных заказов: `174`
- Невалидных заказов: `6`
- Совокупная выручка: `1674536.92`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-201` (Saint Petersburg, Nevsky) с показателем `351539.99`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-201` и составляет `0.6667`.
3. Доля брака на этапе валидации: `0.0333`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 25 | 194289.89 | 0.36 |
| PUP-102 | Moscow | 27 | 249779.44 | 0.5926 |
| PUP-201 | Saint Petersburg | 33 | 351539.99 | 0.6667 |
| PUP-202 | Saint Petersburg | 25 | 241406.73 | 0.56 |
| PUP-301 | Kazan | 33 | 290715.57 | 0.4545 |
| PUP-302 | Kazan | 31 | 346805.3 | 0.4839 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_230000-0009,,returned,pickup_point_id is empty
ORD-20260423_230000-0028,PUP-302,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_230000-0042,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_230000-0047,PUP-101,picked_up,order_value must be positive
ORD-20260423_230000-0126,,returned,pickup_point_id is empty
ORD-20260423_230000-0154,PUP-201,picked_up,order_value must be positive
```