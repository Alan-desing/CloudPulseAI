@echo off
cd /d "%~dp0backend"
if errorlevel 1 exit /b 1

if not exist ".venv\Scripts\python.exe" (
    echo Creando el entorno virtual de Python...
    python -m venv .venv
    if errorlevel 1 (
        echo No se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
)

if not exist ".venv\Scripts\uvicorn.exe" (
    echo Instalando las dependencias del backend...
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo No se pudieron instalar las dependencias.
        pause
        exit /b 1
    )
)

call ".venv\Scripts\activate.bat"
echo.
echo Entorno virtual activo: %VIRTUAL_ENV%
echo API: http://localhost:8000
echo Documentacion: http://localhost:8000/docs
echo.
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
