# 📱 Guía de Phasmophobia para Windows

¡Felicitaciones! Tu aplicación móvil de Phasmophobia está lista para usar en Windows.

## ✅ Estado Actual

- ✅ Kivy 2.2.1 instalado correctamente
- ✅ Todas las dependencias funcionando
- ✅ Aplicación probada y funcionando
- ✅ Interfaz móvil optimizada

## 🚀 Cómo Usar la Aplicación

### Ejecutar la Aplicación

```bash
python phasmophobia_mobile.py
```

### Ejecutar Pruebas

```bash
python test_app.py
```

## 🎮 Características de la Aplicación

### 👻 Pestaña de Entidades
- **Filtrado por evidencias**: Marca las evidencias encontradas para filtrar fantasmas
- **Búsqueda**: Encuentra fantasmas específicos
- **Detalles completos**: Información de cada fantasma
- **Estados de evidencia**: 
  - 🟢 Verde = Confirmado
  - 🔴 Rojo = Imposible
  - ⚪ Gris = Posible

### 🔧 Pestaña de Equipos
- **Herramientas de investigación**: Detalles de cada equipo
- **Consejos de uso**: Cómo usar cada herramienta
- **Búsqueda rápida**: Encuentra herramientas específicas

### 💀 Pestaña de Artefactos Malditos
- **Objetos malditos**: Información de cada artefacto
- **Riesgos**: Probabilidades de caza
- **Consejos de seguridad**: Cómo usarlos sin morir

### 🏠 Pestaña de Localizaciones
- **Mapas del juego**: Información de cada localización
- **Dificultad**: Nivel de complejidad
- **Consejos**: Estrategias para cada mapa

### 📸 Pestaña de Evidencias
- **Tipos de evidencia**: Detalles de cada evidencia
- **Herramientas necesarias**: Qué usar para cada evidencia
- **Consejos de detección**: Cómo encontrar cada evidencia

## 🎯 Cómo Usar el Filtro de Fantasmas

1. **Ve a la pestaña "👻 Entidades"**
2. **Marca las evidencias encontradas**:
   - Toca una evidencia para cambiar su estado
   - Verde = Confirmado (✓)
   - Rojo = Imposible (✗)
   - Gris = Posible (normal)
3. **La lista se filtra automáticamente** mostrando solo los fantasmas posibles
4. **Toca "🗑️ Limpiar Filtros"** para reiniciar

## 🔍 Funciones de Búsqueda

- **Búsqueda en tiempo real**: Escribe en cualquier barra de búsqueda
- **Filtrado automático**: Los resultados se actualizan mientras escribes
- **Búsqueda por nombre**: Encuentra elementos específicos rápidamente

## 🎨 Interfaz Móvil

- **Diseño responsive**: Se adapta a diferentes tamaños de pantalla
- **Controles táctiles**: Optimizado para pantallas táctiles
- **Navegación por pestañas**: Fácil acceso a todas las secciones
- **Colores temáticos**: Diseño oscuro apropiado para el juego

## 📱 Preparación para iOS

### Requisitos para Compilar para iOS

1. **macOS**: Solo se puede compilar en macOS
2. **Xcode**: Versión 12 o superior
3. **Cuenta de desarrollador**: Para distribuir la app
4. **Kivy-iOS**: Herramienta de compilación

### Pasos para iOS (en macOS)

```bash
# Instalar Kivy-iOS
pip install kivy-ios

# Construir la toolchain
toolchain build kivy

# Crear el proyecto iOS
toolchain create PhasmophobiaGuide .

# Compilar
toolchain run PhasmophobiaGuide xcodebuild -configuration Release
```

## 🛠️ Solución de Problemas

### Error: "No module named 'kivy'"
```bash
pip install kivy==2.2.1
```

### Error: "Python no se reconoce"
- Asegúrate de que Python esté en el PATH
- Usa `python3` en lugar de `python` si es necesario

### La aplicación no se abre
```bash
# Ejecuta las pruebas primero
python test_app.py

# Si las pruebas pasan, intenta ejecutar la app
python phasmophobia_mobile.py
```

### Error de gráficos
- Actualiza los drivers de tu tarjeta gráfica
- Verifica que OpenGL esté habilitado

## 📁 Archivos del Proyecto

- `phasmophobia_mobile.py` - Aplicación principal
- `test_app.py` - Script de pruebas
- `requirements_mobile.txt` - Dependencias
- `buildozer.spec` - Configuración para compilación
- `README_iOS.md` - Instrucciones para iOS
- `INSTRUCCIONES_WINDOWS.md` - Este archivo

## 🎮 Consejos de Uso

1. **Durante el juego**: Mantén la aplicación abierta en segundo plano
2. **Filtrado rápido**: Marca evidencias conforme las encuentres
3. **Búsqueda**: Usa la búsqueda para encontrar información específica
4. **Artefactos malditos**: Consulta antes de usar cualquier objeto maldito
5. **Localizaciones**: Revisa la información del mapa antes de empezar

## 🔄 Actualizaciones

Para mantener la aplicación actualizada:

1. **Datos del juego**: Actualiza la información cuando el juego reciba parches
2. **Kivy**: Mantén Kivy actualizado para mejor rendimiento
3. **Nuevos fantasmas**: Agrega información de nuevos fantasmas al juego

## 📞 Soporte

Si encuentras problemas:

1. Ejecuta `python test_app.py` para diagnosticar
2. Verifica que todas las dependencias estén instaladas
3. Revisa los logs en `C:\Users\[usuario]\.kivy\logs\`
4. Consulta la documentación oficial de Kivy

---

¡Disfruta usando tu guía de Phasmophobia en Windows! 👻🎮📱 