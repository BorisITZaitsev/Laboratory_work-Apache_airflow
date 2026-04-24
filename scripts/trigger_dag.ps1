param(
    [string]$DagId = "pick_up_point_pipeline"
)

$ErrorActionPreference = "Stop"
$projectRoot = Split-Path -Parent $PSScriptRoot
$composeFile = Join-Path $projectRoot "docker-compose.yml"

docker compose -f $composeFile exec -T airflow airflow dags unpause $DagId
docker compose -f $composeFile exec -T airflow airflow dags trigger $DagId
