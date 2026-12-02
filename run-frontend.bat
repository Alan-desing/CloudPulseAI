@echo off
cd /d "%~dp0frontend"
if errorlevel 1 exit /b 1

where pnpm >nul 2>nul
if errorlevel 1 (
    echo No se encontro pnpm. Instalalo antes de iniciar el frontend.
    pause
    exit /b 1
)

if not exist "node_modules" (
    echo Instalando las dependencias del frontend con pnpm...
    pnpm install
    if errorlevel 1 (
        echo No se pudieron instalar las dependencias.
        pause
        exit /b 1
    )
)

echo.
echo Frontend: http://localhost:5173
echo.
pnpm dev
