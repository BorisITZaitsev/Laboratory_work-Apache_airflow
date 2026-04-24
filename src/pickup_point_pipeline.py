from __future__ import annotations

import csv
import json
import random
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from statistics import mean
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports" / "generated"

PAYMENT_TYPES = ["online", "cash", "card_on_pickup"]
DELIVERY_MODES = ["courier", "truck", "cross_dock"]
ORDER_STATUSES = ["picked_up", "awaiting_pickup", "returned", "cancelled"]


@dataclass(frozen=True)
class PickupPoint:
    point_id: str
    city: str
    district: str
    capacity: int
    lockers: int


def ensure_runtime_dirs() -> dict[str, str]:
    for directory in (RAW_DIR, PROCESSED_DIR, REPORTS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    return {
        "raw_dir": str(RAW_DIR),
        "processed_dir": str(PROCESSED_DIR),
        "reports_dir": str(REPORTS_DIR),
    }


def build_pickup_points() -> list[PickupPoint]:
    return [
        PickupPoint("PUP-101", "Moscow", "Tverskoy", 220, 60),
        PickupPoint("PUP-102", "Moscow", "Sokol", 180, 42),
        PickupPoint("PUP-201", "Saint Petersburg", "Nevsky", 210, 55),
        PickupPoint("PUP-202", "Saint Petersburg", "Primorsky", 165, 38),
        PickupPoint("PUP-301", "Kazan", "Vakhitovsky", 140, 27),
        PickupPoint("PUP-302", "Kazan", "Novo-Savinovsky", 155, 31),
    ]


def _seed_random(run_stamp: str) -> random.Random:
    seed_value = sum(ord(symbol) for symbol in run_stamp)
    return random.Random(seed_value)


def _select_status(generator: random.Random) -> str:
    threshold = generator.random()
    if threshold < 0.56:
        return "picked_up"
    if threshold < 0.82:
        return "awaiting_pickup"
    if threshold < 0.93:
        return "returned"
    return "cancelled"


def _dt_to_iso(value: datetime | None) -> str:
    return value.isoformat() if value else ""


def _parse_iso(value: str) -> datetime | None:
    return datetime.fromisoformat(value) if value else None


def _serialize_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        raise ValueError(f"No rows to save into {path}")
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def _extract_run_stamp(source_path: Path, prefix: str) -> str:
    stem = source_path.stem
    normalized_prefix = f"{prefix}_"
    if stem.startswith(normalized_prefix):
        return stem[len(normalized_prefix) :]
    return stem


def generate_orders_batch(
    run_stamp: str,
    order_count: int = 180,
    invalid_share: float = 0.07,
) -> dict[str, Any]:
    ensure_runtime_dirs()
    generator = _seed_random(run_stamp)
    points = build_pickup_points()
    batch_start = datetime.now(tz=UTC).replace(microsecond=0)
    orders: list[dict[str, Any]] = []

    for index in range(1, order_count + 1):
        point = generator.choice(points)
        created_at = batch_start - timedelta(hours=generator.randint(2, 96))
        promised_ready_at = created_at + timedelta(hours=generator.randint(3, 36))
        status = _select_status(generator)
        items_count = generator.randint(1, 6)
        order_value = round(generator.uniform(790.0, 18490.0), 2)
        package_weight_kg = round(generator.uniform(0.3, 15.0), 2)
        storage_hours = generator.randint(2, 120)

        if status == "picked_up":
            picked_up_at = promised_ready_at + timedelta(hours=generator.randint(1, 48))
        elif status == "awaiting_pickup":
            picked_up_at = None
        elif status == "returned":
            picked_up_at = promised_ready_at + timedelta(hours=generator.randint(36, 144))
        else:
            picked_up_at = None

        order = {
            "order_id": f"ORD-{run_stamp}-{index:04d}",
            "customer_id": f"CUST-{generator.randint(10000, 99999)}",
            "pickup_point_id": point.point_id,
            "city": point.city,
            "district": point.district,
            "capacity": point.capacity,
            "lockers": point.lockers,
            "created_at": _dt_to_iso(created_at),
            "promised_ready_at": _dt_to_iso(promised_ready_at),
            "picked_up_at": _dt_to_iso(picked_up_at),
            "status": status,
            "delivery_mode": generator.choice(DELIVERY_MODES),
            "payment_type": generator.choice(PAYMENT_TYPES),
            "items_count": items_count,
            "order_value": order_value,
            "package_weight_kg": package_weight_kg,
            "storage_hours": storage_hours,
            "customer_rating": generator.randint(3, 5),
            "return_requested": status == "returned",
            "defect_flag": False,
        }

        if generator.random() < invalid_share:
            defect_type = generator.choice(
                ["missing_point", "negative_value", "broken_dates", "rating_out_of_range"]
            )
            order["defect_flag"] = True
            if defect_type == "missing_point":
                order["pickup_point_id"] = ""
            elif defect_type == "negative_value":
                order["order_value"] = round(-generator.uniform(200.0, 1000.0), 2)
            elif defect_type == "broken_dates":
                order["promised_ready_at"] = _dt_to_iso(created_at - timedelta(hours=1))
            else:
                order["customer_rating"] = 7

        orders.append(order)

    raw_path = RAW_DIR / f"pickup_orders_raw_{run_stamp}.json"
    with raw_path.open("w", encoding="utf-8") as output:
        json.dump(orders, output, indent=2, ensure_ascii=False)

    return {
        "run_stamp": run_stamp,
        "orders_total": len(orders),
        "raw_path": str(raw_path),
    }


def validate_orders(raw_path: str) -> dict[str, Any]:
    ensure_runtime_dirs()
    source_path = Path(raw_path)
    run_stamp = _extract_run_stamp(source_path, "pickup_orders_raw")

    with source_path.open("r", encoding="utf-8") as source:
        raw_orders = json.load(source)

    valid_orders: list[dict[str, Any]] = []
    invalid_orders: list[dict[str, Any]] = []

    for order in raw_orders:
        created_at = _parse_iso(order["created_at"])
        promised_ready_at = _parse_iso(order["promised_ready_at"])
        picked_up_at = _parse_iso(order["picked_up_at"])

        problems: list[str] = []
        if not order["pickup_point_id"]:
            problems.append("pickup_point_id is empty")
        if float(order["order_value"]) <= 0:
            problems.append("order_value must be positive")
        if promised_ready_at and created_at and promised_ready_at <= created_at:
            problems.append("promised_ready_at must be greater than created_at")
        if not 1 <= int(order["customer_rating"]) <= 5:
            problems.append("customer_rating must be between 1 and 5")
        if picked_up_at and promised_ready_at and picked_up_at < promised_ready_at:
            problems.append("picked_up_at cannot be earlier than promised_ready_at")

        if problems:
            invalid_orders.append(
                {
                    "order_id": order["order_id"],
                    "pickup_point_id": order["pickup_point_id"],
                    "status": order["status"],
                    "validation_errors": "; ".join(problems),
                }
            )
            continue

        order["created_at"] = created_at.isoformat() if created_at else ""
        order["promised_ready_at"] = promised_ready_at.isoformat() if promised_ready_at else ""
        order["picked_up_at"] = picked_up_at.isoformat() if picked_up_at else ""
        valid_orders.append(order)

    valid_path = PROCESSED_DIR / f"pickup_orders_valid_{run_stamp}.csv"
    invalid_path = PROCESSED_DIR / f"pickup_orders_invalid_{run_stamp}.csv"

    _serialize_csv(valid_path, valid_orders)
    if invalid_orders:
        _serialize_csv(invalid_path, invalid_orders)
    else:
        invalid_path.write_text(
            "order_id,pickup_point_id,status,validation_errors\n",
            encoding="utf-8",
        )

    return {
        "run_stamp": run_stamp,
        "valid_rows": len(valid_orders),
        "invalid_rows": len(invalid_orders),
        "valid_path": str(valid_path),
        "invalid_path": str(invalid_path),
    }


def enrich_orders(valid_path: str) -> dict[str, Any]:
    ensure_runtime_dirs()
    source_path = Path(valid_path)
    run_stamp = _extract_run_stamp(source_path, "pickup_orders_valid")

    with source_path.open("r", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        valid_orders = list(reader)

    enriched_rows: list[dict[str, Any]] = []
    for order in valid_orders:
        created_at = _parse_iso(order["created_at"])
        promised_ready_at = _parse_iso(order["promised_ready_at"])
        picked_up_at = _parse_iso(order["picked_up_at"])
        storage_hours = int(order["storage_hours"])
        status = order["status"]

        lead_time_hours = round((promised_ready_at - created_at).total_seconds() / 3600, 2)
        pickup_delay_hours = (
            round((picked_up_at - promised_ready_at).total_seconds() / 3600, 2)
            if picked_up_at and promised_ready_at
            else None
        )
        sla_breached = status in {"returned", "cancelled"} or storage_hours > 72
        revenue_segment = (
            "high_value"
            if float(order["order_value"]) >= 12000
            else "standard"
        )

        enriched_rows.append(
            {
                **order,
                "lead_time_hours": lead_time_hours,
                "pickup_delay_hours": pickup_delay_hours if pickup_delay_hours is not None else "",
                "sla_breached": str(sla_breached).lower(),
                "revenue_segment": revenue_segment,
                "load_factor": round(int(order["items_count"]) / int(order["lockers"]), 4),
            }
        )

    enriched_path = PROCESSED_DIR / f"pickup_orders_enriched_{run_stamp}.csv"
    _serialize_csv(enriched_path, enriched_rows)

    return {
        "run_stamp": run_stamp,
        "rows_total": len(enriched_rows),
        "enriched_path": str(enriched_path),
    }


def build_pickup_point_mart(enriched_path: str) -> dict[str, Any]:
    ensure_runtime_dirs()
    source_path = Path(enriched_path)
    run_stamp = _extract_run_stamp(source_path, "pickup_orders_enriched")

    with source_path.open("r", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        rows = list(reader)

    grouped_rows: defaultdict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped_rows[row["pickup_point_id"]].append(row)

    mart_rows: list[dict[str, Any]] = []
    for point_id, point_rows in sorted(grouped_rows.items()):
        orders_total = len(point_rows)
        status_counter = Counter(row["status"] for row in point_rows)
        revenue_total = round(sum(float(row["order_value"]) for row in point_rows), 2)
        on_time_count = sum(
            1
            for row in point_rows
            if row["status"] == "picked_up"
            and row["pickup_delay_hours"]
            and float(row["pickup_delay_hours"]) <= 24
        )
        ratings = [int(row["customer_rating"]) for row in point_rows]
        storage_values = [int(row["storage_hours"]) for row in point_rows]
        sla_breaches = sum(row["sla_breached"] == "true" for row in point_rows)
        sample_row = point_rows[0]

        mart_rows.append(
            {
                "pickup_point_id": point_id,
                "city": sample_row["city"],
                "district": sample_row["district"],
                "orders_total": orders_total,
                "picked_up_orders": status_counter["picked_up"],
                "awaiting_pickup_orders": status_counter["awaiting_pickup"],
                "returned_orders": status_counter["returned"],
                "cancelled_orders": status_counter["cancelled"],
                "revenue_total": revenue_total,
                "avg_rating": round(mean(ratings), 2),
                "avg_storage_hours": round(mean(storage_values), 2),
                "on_time_pickup_share": round(on_time_count / orders_total, 4),
                "sla_breach_share": round(sla_breaches / orders_total, 4),
            }
        )

    mart_path = PROCESSED_DIR / f"pickup_point_mart_{run_stamp}.csv"
    _serialize_csv(mart_path, mart_rows)

    return {
        "run_stamp": run_stamp,
        "pickup_points_total": len(mart_rows),
        "mart_path": str(mart_path),
    }


def build_markdown_report(
    mart_path: str,
    invalid_path: str,
    valid_rows: int,
    invalid_rows: int,
) -> dict[str, Any]:
    ensure_runtime_dirs()
    mart_source = Path(mart_path)
    run_stamp = _extract_run_stamp(mart_source, "pickup_point_mart")

    with mart_source.open("r", encoding="utf-8", newline="") as source:
        mart_rows = list(csv.DictReader(source))

    total_revenue = round(sum(float(row["revenue_total"]) for row in mart_rows), 2)
    top_point = max(mart_rows, key=lambda row: float(row["revenue_total"]))
    riskiest_point = max(mart_rows, key=lambda row: float(row["sla_breach_share"]))

    invalid_preview = ""
    invalid_source = Path(invalid_path)
    if invalid_source.exists():
        invalid_preview = invalid_source.read_text(encoding="utf-8").strip()

    report_lines = [
        "# Отчет по DAG `pickup_point_pipeline`",
        "",
        f"- Идентификатор запуска: `{run_stamp}`",
        f"- Валидных заказов: `{valid_rows}`",
        f"- Невалидных заказов: `{invalid_rows}`",
        f"- Совокупная выручка: `{total_revenue}`",
        "",
        "## Ключевые выводы",
        "",
        (
            f"1. Лидером по выручке стал пункт `{top_point['pickup_point_id']}` "
            f"({top_point['city']}, {top_point['district']}) с показателем "
            f"`{top_point['revenue_total']}`."
        ),
        (
            f"2. Наибольшая доля SLA-нарушений у пункта `{riskiest_point['pickup_point_id']}` "
            f"и составляет `{riskiest_point['sla_breach_share']}`."
        ),
        (
            f"3. Доля брака на этапе валидации: "
            f"`{round(invalid_rows / max(valid_rows + invalid_rows, 1), 4)}`."
        ),
        "",
        "## Сводная витрина по пунктам выдачи",
        "",
        "| ПВЗ | Город | Всего заказов | Выручка | Доля SLA-нарушений |",
        "| --- | --- | ---: | ---: | ---: |",
    ]

    for row in mart_rows:
        report_lines.append(
            "| "
            f"{row['pickup_point_id']} | {row['city']} | {row['orders_total']} | "
            f"{row['revenue_total']} | {row['sla_breach_share']} |"
        )

    report_lines.extend(
        [
            "",
            "## Пример невалидных строк",
            "",
            "```csv",
            invalid_preview if invalid_preview else "Нет невалидных записей",
            "```",
        ]
    )

    report_path = REPORTS_DIR / f"pickup_point_summary_{run_stamp}.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8")

    return {
        "run_stamp": run_stamp,
        "report_path": str(report_path),
        "top_pickup_point": top_point["pickup_point_id"],
        "total_revenue": total_revenue,
    }
