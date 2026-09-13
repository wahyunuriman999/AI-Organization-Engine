# Start the AI-Organization-Engine Server
$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $ScriptDir

if (-not (Test-Path ".\venv")) {
    Write-Host "Virtual environment not found. Please run the setup first."
    exit 1
}

$env:PYTHONPATH = "src"
.\venv\Scripts\uvicorn ai_org_engine.main:app --host 0.0.0.0 --port 8000 --reload
