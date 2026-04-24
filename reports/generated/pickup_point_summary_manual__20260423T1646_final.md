# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `manual__20260423T1646_final`
- Валидных заказов: `173`
- Невалидных заказов: `7`
- Совокупная выручка: `1734773.79`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-101` (Moscow, Tverskoy) с показателем `371537.37`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-202` и составляет `0.6875`.
3. Доля брака на этапе валидации: `0.0389`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 38 | 371537.37 | 0.5526 |
| PUP-102 | Moscow | 25 | 253430.36 | 0.4 |
| PUP-201 | Saint Petersburg | 24 | 260166.06 | 0.5833 |
| PUP-202 | Saint Petersburg | 32 | 303838.4 | 0.6875 |
| PUP-301 | Kazan | 24 | 235898.11 | 0.5 |
| PUP-302 | Kazan | 30 | 309903.49 | 0.4667 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-manual__20260423T1646_final-0096,PUP-201,picked_up,promised_ready_at must be greater than created_at
ORD-manual__20260423T1646_final-0099,PUP-201,returned,promised_ready_at must be greater than created_at
ORD-manual__20260423T1646_final-0101,PUP-302,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-manual__20260423T1646_final-0122,PUP-301,picked_up,order_value must be positive
ORD-manual__20260423T1646_final-0131,PUP-302,awaiting_pickup,customer_rating must be between 1 and 5
ORD-manual__20260423T1646_final-0132,,picked_up,pickup_point_id is empty
ORD-manual__20260423T1646_final-0159,,picked_up,pickup_point_id is empty
```