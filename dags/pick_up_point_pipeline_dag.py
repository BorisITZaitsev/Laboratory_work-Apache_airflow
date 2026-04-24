from __future__ import annotations

import sys
from pathlib import Path

from pendulum import datetime

LOCAL_SRC_DIR = Path(__file__).resolve().parents[1] / "src"
CONTAINER_SRC_DIR = Path("/opt/airflow/project/src")
for candidate in (LOCAL_SRC_DIR, CONTAINER_SRC_DIR):
    if candidate.exists() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from airflow.sdk import Param, dag, get_current_context, task

from pickup_point_pipeline import (
    build_markdown_report,
    build_pickup_point_mart,
    ensure_runtime_dirs,
    enrich_orders,
    generate_orders_batch,
    validate_orders,
)


@dag(
    dag_id="pick_up_point_pipeline",
    schedule="*/10 * * * *",
    start_date=datetime(2026, 4, 20, tz="Europe/Moscow"),
    catchup=False,
    tags=["bigdata", "lab", "pick-up-point"],
    params={
        "orders_count": Param(180, type="integer", minimum=50, maximum=1000),
        "invalid_share": Param(0.07, type="number", minimum=0, maximum=0.3),
    },
)
def pick_up_point_pipeline() -> None:
    @task
    def prepare_workspace() -> dict[str, str]:
        return ensure_runtime_dirs()

    @task
    def generate_raw_orders() -> dict[str, str | int]:
        context = get_current_context()
        run_moment = context.get("logical_date") or context.get("run_after")
        if run_moment is not None:
            run_stamp = run_moment.strftime("%Y%m%d_%H%M%S")
        else:
            run_stamp = (
                str(context["run_id"])
                .replace(":", "_")
                .replace("-", "_")
                .replace(".", "_")
            )
        params = context["params"]
        return generate_orders_batch(
            run_stamp=run_stamp,
            order_count=int(params["orders_count"]),
            invalid_share=float(params["invalid_share"]),
        )

    @task
    def validate_raw_orders(raw_result: dict[str, str | int]) -> dict[str, str | int]:
        return validate_orders(str(raw_result["raw_path"]))

    @task
    def enrich_valid_orders(validation_result: dict[str, str | int]) -> dict[str, str | int]:
        return enrich_orders(str(validation_result["valid_path"]))

    @task
    def aggregate_pickup_points(enrichment_result: dict[str, str | int]) -> dict[str, str | int]:
        return build_pickup_point_mart(str(enrichment_result["enriched_path"]))

    @task
    def create_summary_report(
        mart_result: dict[str, str | int],
        validation_result: dict[str, str | int],
    ) -> dict[str, str | int | float]:
        return build_markdown_report(
            mart_path=str(mart_result["mart_path"]),
            invalid_path=str(validation_result["invalid_path"]),
            valid_rows=int(validation_result["valid_rows"]),
            invalid_rows=int(validation_result["invalid_rows"]),
        )

    workspace_ready = prepare_workspace()
    raw_result = generate_raw_orders()
    validation_result = validate_raw_orders(raw_result)
    enrichment_result = enrich_valid_orders(validation_result)
    mart_result = aggregate_pickup_points(enrichment_result)
    report_result = create_summary_report(mart_result, validation_result)

    workspace_ready >> raw_result
    raw_result >> validation_result >> enrichment_result >> mart_result >> report_result


pick_up_point_pipeline()
