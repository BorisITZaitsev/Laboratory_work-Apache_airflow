# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_231000`
- Валидных заказов: `168`
- Невалидных заказов: `12`
- Совокупная выручка: `1645048.86`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-101` (Moscow, Tverskoy) с показателем `315594.85`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-201` и составляет `0.5333`.
3. Доля брака на этапе валидации: `0.0667`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 33 | 315594.85 | 0.4242 |
| PUP-102 | Moscow | 29 | 257380.87 | 0.4828 |
| PUP-201 | Saint Petersburg | 30 | 292891.87 | 0.5333 |
| PUP-202 | Saint Petersburg | 27 | 280694.0 | 0.4815 |
| PUP-301 | Kazan | 27 | 296719.03 | 0.4074 |
| PUP-302 | Kazan | 22 | 201768.24 | 0.5 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_231000-0050,PUP-201,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_231000-0069,PUP-101,returned,customer_rating must be between 1 and 5
ORD-20260423_231000-0073,PUP-201,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_231000-0089,PUP-302,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_231000-0105,PUP-302,picked_up,promised_ready_at must be greater than created_at
ORD-20260423_231000-0114,PUP-201,cancelled,promised_ready_at must be greater than created_at
ORD-20260423_231000-0124,PUP-302,awaiting_pickup,customer_rating must be between 1 and 5
ORD-20260423_231000-0135,PUP-302,picked_up,customer_rating must be between 1 and 5
ORD-20260423_231000-0141,,picked_up,pickup_point_id is empty
ORD-20260423_231000-0166,,picked_up,pickup_point_id is empty
ORD-20260423_231000-0177,PUP-302,picked_up,order_value must be positive
ORD-20260423_231000-0180,PUP-301,picked_up,customer_rating must be between 1 and 5
```