$ErrorActionPreference = "Stop"
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { throw "Docker Desktop is required and must be running." }
docker compose up --build -d
if ($LASTEXITCODE -ne 0) { throw "Docker Compose failed. Run docker compose logs for details." }
Write-Host "EnterpriseX starting. Frontend: http://localhost:3020"
Write-Host "Express API: http://localhost:4020/health"
Write-Host "FastAPI docs: http://localhost:8020/docs"
