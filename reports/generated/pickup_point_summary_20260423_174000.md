# Отчет по DAG `pickup_point_pipeline`

- Идентификатор запуска: `20260423_174000`
- Валидных заказов: `172`
- Невалидных заказов: `8`
- Совокупная выручка: `1697927.02`

## Ключевые выводы

1. Лидером по выручке стал пункт `PUP-102` (Moscow, Sokol) с показателем `369140.1`.
2. Наибольшая доля SLA-нарушений у пункта `PUP-202` и составляет `0.6071`.
3. Доля брака на этапе валидации: `0.0444`.

## Сводная витрина по пунктам выдачи

| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |
| --- | --- | ---: | ---: | ---: |
| PUP-101 | Moscow | 33 | 342118.16 | 0.6061 |
| PUP-102 | Moscow | 33 | 369140.1 | 0.5758 |
| PUP-201 | Saint Petersburg | 26 | 255430.4 | 0.5385 |
| PUP-202 | Saint Petersburg | 28 | 253938.66 | 0.6071 |
| PUP-301 | Kazan | 31 | 277738.3 | 0.4839 |
| PUP-302 | Kazan | 21 | 199561.4 | 0.3333 |

## Пример невалидных строк

```csv
order_id,pickup_point_id,status,validation_errors
ORD-20260423_174000-0019,PUP-102,picked_up,order_value must be positive
ORD-20260423_174000-0048,PUP-301,awaiting_pickup,order_value must be positive
ORD-20260423_174000-0085,PUP-201,picked_up,customer_rating must be between 1 and 5
ORD-20260423_174000-0101,PUP-102,returned,promised_ready_at must be greater than created_at
ORD-20260423_174000-0103,,picked_up,pickup_point_id is empty
ORD-20260423_174000-0114,PUP-301,awaiting_pickup,promised_ready_at must be greater than created_at
ORD-20260423_174000-0121,PUP-301,picked_up,customer_rating must be between 1 and 5
ORD-20260423_174000-0170,PUP-302,picked_up,customer_rating must be between 1 and 5
```