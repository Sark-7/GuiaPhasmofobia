import PyInstaller.__main__
import os

# Configuración para crear un ejecutable de un solo archivo con iconos múltiples
PyInstaller.__main__.run([
    'aprendiend.py',  # Archivo principal
    '--onefile',  # Crear un solo archivo ejecutable
    '--windowed',  # No mostrar consola al ejecutar
    '--name=Guía Phasmofobia Español',  # Nombre del ejecutable
    '--icon=icons/ICON256.ico',  # Icono principal (256px)
    '--clean',  # Limpiar archivos temporales
    '--noconfirm',  # No preguntar antes de sobrescribir
    '--add-data=icons/ICON16.ico;icons',  # Incluir icono 16px
    '--add-data=icons/ICON32.ico;icons',  # Incluir icono 32px
    '--add-data=icons/ICON256.ico;icons',  # Incluir icono 256px
    '--add-data=icons/ICON16.png;icons',  # Incluir icono PNG 16px
    '--add-data=icons/ICON32.png;icons',  # Incluir icono PNG 32px
    '--add-data=icons/ICON256.png;icons',  # Incluir icono PNG 256px
    '--manifest=app.manifest',  # Incluir manifiesto para Windows
]) 