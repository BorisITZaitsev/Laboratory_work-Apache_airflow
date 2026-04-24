param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$AirflowArgs
)

$ErrorActionPreference = "Stop"
$projectRoot = Split-Path -Parent $PSScriptRoot
$composeFile = Join-Path $projectRoot "docker-compose.yml"

if (-not $AirflowArgs) {
    throw "Передай аргументы CLI Airflow, например: .\\scripts\\airflow_cli.ps1 dags list"
}

docker compose -f $composeFile exec -T airflow airflow @AirflowArgs
