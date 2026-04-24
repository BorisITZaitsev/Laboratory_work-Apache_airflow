# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_190000`
- Валидных заказов: `158`
- Невалидных заказов: `22`
- Совокупная выручка: `1487206.57`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-302` (Kazan, Novo-Savinovsky) с показателем `264728.43`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-102` и составляет `0.64`.
3. Доля брака на этапе валидации: `0.1222`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 23 | 222860.66 | 0.3913 |
| PUP-102 | Moscow | 25 | 245903.51 | 0.64 |
| PUP-201 | Saint Petersburg | 27 | 241824.27 | 0.5185 |
| PUP-202 | Saint Petersburg | 32 | 264234.34 | 0.4375 |
| PUP-301 | Kazan | 23 | 247655.36 | 0.4348 |
| PUP-302 | Kazan | 28 | 264728.43 | 0.5357 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_190000-0010,PUP-102,awaiting_pickup,order_value must be positive
ORD-20260423_190000-0015,PUP-202,picked_up,customer_rating must be between 1 and 5
ORD-20260423_190000-0026,PUP-102,returned,customer_rating must be between 1 and 5
ORD-20260423_190000-0032,PUP-101,picked_up,order_value must be positive
ORD-20260423_190000-0065,PUP-202,awaiting_pickup,order_value must be positive
ORD-20260423_190000-0067,PUP-202,picked_up,customer_rating must be between 1 and 5
ORD-20260423_190000-0072,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_190000-0082,PUP-101,awaiting_pickup,order_value must be positive
ORD-20260423_190000-0091,PUP-101,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_190000-0092,PUP-201,returned,customer_rating must be between 1 and 5
ORD-20260423_190000-0097,PUP-102,picked_up,customer_rating must be between 1 and 5
ORD-20260423_190000-0099,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_190000-0102,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_190000-0112,PUP-301,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_190000-0121,PUP-101,awaiting_pickup,order_value must be positive
ORD-20260423_190000-0122,PUP-102,returned,order_value must be positive
ORD-20260423_190000-0131,PUP-101,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_190000-0133,PUP-301,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_190000-0163,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_190000-0167,PUP-101,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_190000-0170,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_190000-0177,PUP-101,awaiting_pickup,order_value must be positive
```