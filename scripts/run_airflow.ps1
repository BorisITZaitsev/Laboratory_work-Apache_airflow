param()

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $PSScriptRoot
$composeFile = Join-Path $projectRoot "docker-compose.yml"

foreach ($relativePath in @(
    ".airflow",
    ".airflow\\logs",
    "config",
    "dags",
    "src",
    "data",
    "data\\raw",
    "data\\processed",
    "reports",
    "reports\\generated"
)) {
    $target = Join-Path $projectRoot $relativePath
    if (-not (Test-Path $target)) {
        New-Item -ItemType Directory -Path $target | Out-Null
    }
}

docker compose -f $composeFile up -d

Write-Host ""
Write-Host "Airflow запускается в Docker."
Write-Host "UI: http://localhost:8080"
Write-Host "Логи: docker compose -f $composeFile logs -f airflow"
Write-Host ""
Write-Host "После первого старта создай пользователя командой:"
Write-Host ".\\scripts\\airflow_cli.ps1 users create --username admin --firstname Big --lastname Data --role Admin --email admin@example.com --password admin"
