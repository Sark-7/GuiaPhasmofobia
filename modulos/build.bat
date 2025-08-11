@echo off
echo ========================================
echo    CONSTRUYENDO PHASMOPHOBIA GUIDE
echo ========================================
echo.

echo 1. Instalando dependencias...
pip install -r requirements.txt

echo.
echo 2. Creando icono de fantasma...
python create_icon.py

echo.
echo 3. Generando ejecutable...
python build_exe.py

echo.
echo 4. Limpiando archivos temporales...
if exist build rmdir /s /q build
if exist __pycache__ rmdir /s /q __pycache__
if exist *.spec del *.spec

echo.
echo ========================================
echo    ¡EJECUTABLE CREADO EXITOSAMENTE!
echo ========================================
echo.
echo El archivo ejecutable se encuentra en:
echo dist\PhasmophobiaGuide.exe
echo.
pause 