# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_223000`
- Валидных заказов: `165`
- Невалидных заказов: `15`
- Совокупная выручка: `1615566.28`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-302` (Kazan, Novo-Savinovsky) с показателем `309263.85`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-302` и составляет `0.6774`.
3. Доля брака на этапе валидации: `0.0833`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 27 | 260781.56 | 0.5926 |
| PUP-102 | Moscow | 30 | 307107.36 | 0.5 |
| PUP-201 | Saint Petersburg | 26 | 273844.64 | 0.4231 |
| PUP-202 | Saint Petersburg | 30 | 288114.91 | 0.4667 |
| PUP-301 | Kazan | 21 | 176453.96 | 0.5238 |
| PUP-302 | Kazan | 31 | 309263.85 | 0.6774 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_223000-0004,,picked_up,pickup_point_id is empty
ORD-20260423_223000-0022,PUP-301,returned,order_value must be positive
ORD-20260423_223000-0024,PUP-201,picked_up,order_value must be positive
ORD-20260423_223000-0046,PUP-101,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_223000-0050,PUP-102,picked_up,order_value must be positive
ORD-20260423_223000-0069,PUP-102,picked_up,order_value must be positive
ORD-20260423_223000-0074,,picked_up,pickup_point_id is empty
ORD-20260423_223000-0076,PUP-102,awaiting_pickup,order_value must be positive
ORD-20260423_223000-0086,PUP-202,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_223000-0111,PUP-202,picked_up,order_value must be positive
ORD-20260423_223000-0123,PUP-102,awaiting_pickup,order_value must be positive
ORD-20260423_223000-0130,PUP-101,picked_up,order_value must be positive
ORD-20260423_223000-0139,PUP-102,picked_up,order_value must be positive
ORD-20260423_223000-0147,,awaiting_pickup,pickup_point_id is empty
ORD-20260423_223000-0160,PUP-301,picked_up,promised_ready_at must be greater than created_at
```