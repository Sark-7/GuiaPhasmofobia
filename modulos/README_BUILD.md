# 🎭 Construcción del Ejecutable - Phasmophobia Guide

## 📋 Requisitos Previos

1. **Python 3.7 o superior** instalado en tu sistema
2. **pip** (gestor de paquetes de Python)
3. **Conexión a internet** para descargar dependencias

## 🚀 Construcción Automática (Recomendado)

### Opción 1: Script Automático (Windows)
```bash
# Simplemente ejecuta el archivo batch
build.bat
```

### Opción 2: Comandos Manuales
```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Crear el icono de fantasma
python create_icon.py

# 3. Generar el ejecutable
python build_exe.py
```

## 📁 Archivos Generados

Después de la construcción, encontrarás:

- **`dist/PhasmophobiaGuide.exe`** - El ejecutable principal
- **`ghost_icon.ico`** - Icono del fantasma generado
- **`build/`** - Archivos temporales (se eliminan automáticamente)

## 🎯 Características del Ejecutable

- ✅ **Un solo archivo**: No necesita instalación
- ✅ **Icono personalizado**: Fantasma azul con ojos rojos
- ✅ **Sin consola**: Interfaz gráfica limpia
- ✅ **Portable**: Funciona en cualquier PC con Windows
- ✅ **Tamaño optimizado**: Incluye solo lo necesario

## 🔧 Solución de Problemas

### Error: "pyinstaller no se reconoce"
```bash
pip install pyinstaller
```

### Error: "pillow no se reconoce"
```bash
pip install pillow
```

### Error: "No se puede crear el icono"
- Asegúrate de tener permisos de escritura en el directorio
- Verifica que Python esté instalado correctamente

### El ejecutable es muy grande
- Es normal, incluye Python y todas las dependencias
- Tamaño típico: 50-100 MB

## 📦 Distribución

Para distribuir la aplicación:

1. Copia `dist/PhasmophobiaGuide.exe` a cualquier ubicación
2. El ejecutable funciona de forma independiente
3. No necesita instalación ni archivos adicionales

## 🎨 Personalización del Icono

Si quieres cambiar el icono:

1. Modifica `create_icon.py` para cambiar colores o diseño
2. Ejecuta `python create_icon.py` para regenerar
3. Vuelve a ejecutar `python build_exe.py`

## 📞 Soporte

Si tienes problemas:
1. Verifica que Python esté en el PATH
2. Asegúrate de tener permisos de administrador
3. Revisa que no haya antivirus bloqueando la creación

---

**¡Disfruta de tu Guía de Phasmophobia portátil! 👻** 