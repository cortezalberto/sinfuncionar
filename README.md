# Sistema de Gestión de Biblioteca Escolar

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Educational-green)

Sistema completo de gestión de biblioteca escolar implementado en **Python puro** utilizando **paradigma funcional** (sin clases POO personalizadas). Desarrollado como proyecto educativo para demostrar conceptos avanzados de programación funcional, manejo de datos y validaciones robustas.

---

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Arquitectura](#-arquitectura)
- [Módulos y Funcionalidades](#-módulos-y-funcionalidades)
- [Modelos de Datos](#-modelos-de-datos)
- [Configuración](#-configuración)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Limitaciones y Consideraciones](#-limitaciones-y-consideraciones)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

---

## 🎯 Características

### Gestión Completa de Biblioteca

- **📚 Catálogo de Libros**
  - Registro con ISBN de 13 dígitos
  - Información completa: título, autor, editorial, año, categoría, ubicación
  - Control de ejemplares totales y disponibles
  - Búsqueda por ISBN o título (parcial, case-insensitive)
  - Filtrado por disponibilidad y categoría
  - Actualización y eliminación con validaciones

- **👥 Gestión de Usuarios**
  - Tres tipos: Estudiantes, Profesores, Personal
  - IDs autogenerados (U001, U002, ...)
  - Validación de email y teléfono
  - Límites de préstamo por tipo de usuario
  - Suspensión y reactivación de cuentas
  - Historial de préstamos y multas

- **📖 Sistema de Préstamos**
  - Préstamos con fechas automáticas según tipo de usuario
  - IDs autogenerados (P-000001, P-000002, ...)
  - Validaciones exhaustivas (disponibilidad, límites, suspensiones)
  - Renovación de préstamos
  - Seguimiento de estado (Activo, Devuelto, Vencido)
  - Cálculo automático de días de retraso

- **💰 Sistema de Multas**
  - Generación automática al devolver con retraso
  - IDs autogenerados (M-000001, M-000002, ...)
  - Multa: $500 por día, máximo $50,000
  - Descuento del 50% para estudiantes en primera multa
  - Registro de pagos
  - Reportes de multas pendientes y pagadas

- **📌 Sistema de Reservas**
  - Reservas cuando no hay ejemplares disponibles
  - IDs autogenerados (R-000001, R-000002, ...)
  - Cola de espera con prioridades
  - Notificaciones de disponibilidad
  - Expiración automática (7 días)
  - Conversión de reserva a préstamo

- **📊 Reportes y Estadísticas**
  - Libros más prestados (top N configurable)
  - Usuarios más activos
  - Libros nunca prestados
  - Préstamos vencidos con multas estimadas
  - Estadísticas de multas (total, pagadas, pendientes)
  - Ocupación de la biblioteca (porcentaje)

### Características Técnicas

- **Sin POO personalizada**: Solo funciones y estructuras de datos nativas
- **Sin expresiones regulares**: Validaciones con métodos de string
- **Sin enumeraciones**: Contadores manuales
- **Sin excepciones personalizadas**: Manejo de errores con return None y prints
- **Persistencia CSV**: 5 archivos separados para mejor organización
- **Sistema de backup**: Creación de copias de seguridad con timestamp
- **Validaciones robustas**: Input validation con reintentos
- **Menús interactivos**: Navegación con match/case (Python 3.10+)
- **Type hints**: Anotaciones de tipo para mejor legibilidad
- **Documentación completa**: Docstrings en todas las funciones
- **Compatibilidad Windows**: Salida ASCII sin emojis (evita errores Unicode)

---

## 💻 Requisitos

### Requisitos de Sistema

- **Python 3.10 o superior** (requerido para `match/case`)
- Sistema operativo: Windows, Linux o macOS
- Espacio en disco: ~10 MB (incluyendo datos)

### Dependencias

**Ninguna dependencia externa.** El proyecto utiliza únicamente la biblioteca estándar de Python:

- `csv` - Persistencia de datos
- `pathlib` - Manejo de rutas de archivos
- `datetime` / `timedelta` - Manejo de fechas
- `typing` - Type hints
- `shutil` - Creación de backups

---

## 🚀 Instalación

### 1. Obtener el Proyecto

Descarga el proyecto o extrae el archivo ZIP en una carpeta local.

```bash
cd tupadp1bibli-main
```

### 2. Verificar Versión de Python

```bash
python --version
```

Debe mostrar Python 3.10 o superior.

### 3. Estructura Inicial

El proyecto creará automáticamente la carpeta `data/` en la primera ejecución. No es necesaria configuración adicional.

---

## 🎮 Uso

### Ejecutar el Sistema

```bash
python main.py
```

### Navegación por Menús

El sistema presenta un menú principal con 7 opciones:

```
==================================================
  SISTEMA DE GESTIÓN DE BIBLIOTECA ESCOLAR
==================================================
1. Gestión del Catálogo de Libros
2. Gestión de Usuarios
3. Gestión de Préstamos
4. Gestión de Multas
5. Gestión de Reservas
6. Reportes y Estadísticas
7. Guardar Datos y Crear Backup
0. Salir del Sistema
==================================================
```

Cada opción abre un submenú con operaciones específicas.

### Operaciones Básicas

#### Agregar un Libro

1. Seleccionar opción `1` (Gestión del Catálogo)
2. Seleccionar opción `1` (Agregar nuevo libro)
3. Ingresar:
   - ISBN (13 dígitos)
   - Título
   - Autor
   - Editorial
   - Año de publicación
   - Categoría (Ficción, No Ficción, Académico, Referencia, Infantil)
   - Total de ejemplares
   - Ubicación (opcional)

#### Registrar un Usuario

1. Seleccionar opción `2` (Gestión de Usuarios)
2. Seleccionar opción `1` (Registrar nuevo usuario)
3. Ingresar:
   - Nombre completo
   - Tipo (Estudiante, Profesor, Personal)
   - Email
   - Teléfono

El sistema asigna automáticamente un ID único (ej: U001).

#### Realizar un Préstamo

1. Seleccionar opción `3` (Gestión de Préstamos)
2. Seleccionar opción `1` (Realizar nuevo préstamo)
3. Ingresar:
   - ID de usuario
   - ISBN del libro

El sistema valida automáticamente:
- Usuario activo (no suspendido)
- Límite de préstamos no excedido
- Libro disponible
- Genera fecha de devolución según tipo de usuario

#### Devolver un Libro

1. Seleccionar opción `3` (Gestión de Préstamos)
2. Seleccionar opción `2` (Devolver libro)
3. Ingresar ID del préstamo

El sistema:
- Calcula días de retraso
- Genera multa automáticamente si hay retraso
- Actualiza disponibilidad del libro
- Notifica reservas pendientes si existen

---

## 📁 Estructura del Proyecto

```
Nofunciona-main/
│
├── main.py                 # Archivo principal (2,040 líneas)
├── README.md              # Este archivo
├── CLAUDE.md              # Documentación para Claude Code
├── HISTORIAS_USUARIO.md   # Historias de usuario del sistema
├── rubrica.md             # Rúbrica de evaluación
│
└── data/                  # Carpeta de datos (autogenerada)
    ├── catalogo_libros.csv
    ├── usuarios.csv
    ├── prestamos.csv
    ├── reservas.csv
    └── multas.csv
```

### Archivos de Datos (CSV)

Cada archivo almacena un tipo específico de datos en formato CSV:

- **catalogo_libros.csv**: Catálogo de libros con ISBN como identificador
- **usuarios.csv**: Información de usuarios registrados
- **prestamos.csv**: Registro de préstamos (activos e históricos)
- **reservas.csv**: Registro de reservas
- **multas.csv**: Registro de multas

---

## 🏗️ Arquitectura

### Paradigma Funcional

El sistema está implementado completamente con **funciones puras** y **estructuras de datos nativas** de Python:

- **Diccionarios** para entidades únicas (libros, usuarios)
- **Listas** para colecciones secuenciales (préstamos, reservas, multas)
- **Funciones puras** sin efectos secundarios (excepto I/O)

### Capas del Sistema

```
┌─────────────────────────────────────┐
│         CAPA DE INTERFAZ            │
│   (Menús, Input/Output, Validación) │
├─────────────────────────────────────┤
│       CAPA DE LÓGICA DE NEGOCIO     │
│  (Gestión de Catálogo, Usuarios,    │
│   Préstamos, Multas, Reservas)      │
├─────────────────────────────────────┤
│      CAPA DE PERSISTENCIA           │
│     (JSON Read/Write, Backups)      │
├─────────────────────────────────────┤
│      CAPA DE UTILIDADES             │
│  (Validaciones, Fechas, Búsquedas)  │
└─────────────────────────────────────┘
```

### Organización del Código

El archivo `main.py` está organizado en secciones claramente delimitadas (~2,040 líneas):

1. **Imports y Constantes** (líneas 1-63)
2. **Funciones de Validación** (líneas 64-136) - Sin expresiones regulares
3. **Utilidades de Fechas** (líneas 137-165)
4. **Persistencia** (líneas 166-230) - CSV con UTF-8
5. **Gestión de Catálogo** (líneas 231-354)
6. **Gestión de Usuarios** (líneas 355-469)
7. **Gestión de Préstamos** (líneas 470-648)
8. **Gestión de Multas** (líneas 649-737)
9. **Gestión de Reservas** (líneas 738-918)
10. **Reportes** (líneas 919-1060)
11. **Input Interactivo** (líneas 1061-1084)
12. **Menús UI** (líneas 1085+) - Salida ASCII sin emojis
13. **Función Principal** (línea final)

---

## 🔧 Módulos y Funcionalidades

### 1. Validaciones

| Función | Descripción |
|---------|-------------|
| `validar_isbn(isbn: str)` | Valida ISBN de 13 dígitos |
| `validar_email(email: str)` | Valida formato de email |
| `validar_telefono(telefono: str)` | Valida teléfono (7-15 dígitos) |
| `validar_fecha(fecha: str)` | Valida formato YYYY-MM-DD |
| `validar_entero_positivo(valor: str)` | Valida entero > 0 |
| `validar_anio(anio: int)` | Valida año entre 1450 y actual |

### 2. Gestión de Catálogo

| Función | Descripción |
|---------|-------------|
| `agregar_libro(catalogo, datos_libro)` | Agrega libro con validaciones |
| `buscar_libro(catalogo, isbn)` | Busca por ISBN |
| `buscar_por_titulo(catalogo, titulo)` | Búsqueda parcial por título |
| `listar_catalogo(catalogo, filtro)` | Lista con filtros |
| `actualizar_libro(catalogo, isbn, datos)` | Actualiza información |
| `eliminar_libro(catalogo, prestamos, isbn)` | Elimina si no hay préstamos activos |

### 3. Gestión de Usuarios

| Función | Descripción |
|---------|-------------|
| `generar_id_usuario(usuarios)` | Genera ID autoincremental |
| `registrar_usuario(usuarios, datos)` | Registra nuevo usuario |
| `buscar_usuario(usuarios, id_usuario)` | Busca por ID |
| `listar_usuarios(usuarios, tipo)` | Lista por tipo |
| `actualizar_usuario(usuarios, id, datos)` | Actualiza información |
| `suspender_usuario(usuarios, id, suspender)` | Suspende/reactiva |

### 4. Gestión de Préstamos

| Función | Descripción |
|---------|-------------|
| `generar_id_prestamo(prestamos)` | Genera ID autoincremental |
| `realizar_prestamo(catalogo, usuarios, prestamos, id_usuario, isbn)` | Realiza préstamo con validaciones |
| `devolver_libro(catalogo, prestamos, multas, reservas, id_prestamo)` | Procesa devolución y multas |
| `renovar_prestamo(prestamos, id_prestamo, dias)` | Renueva préstamo |
| `listar_prestamos_activos(prestamos, filtro)` | Lista activos |
| `listar_vencidos(prestamos)` | Lista vencidos |

### 5. Gestión de Multas

| Función | Descripción |
|---------|-------------|
| `calcular_multa(fecha_prevista, fecha_real, tipo_usuario)` | Calcula multa con descuentos |
| `registrar_multa(multas, id_usuario, id_prestamo, monto, dias)` | Registra nueva multa |
| `registrar_pago_multa(multas, id_multa)` | Marca como pagada |
| `listar_multas_pendientes(multas, id_usuario)` | Lista pendientes |
| `calcular_total_multas_pendientes(multas, id_usuario)` | Suma total pendiente |

### 6. Gestión de Reservas

| Función | Descripción |
|---------|-------------|
| `crear_reserva(reservas, usuarios, catalogo, prestamos, id_usuario, isbn)` | Crea reserva |
| `notificar_disponibilidad(reservas, catalogo, isbn)` | Notifica disponibilidad |
| `cumplir_reserva(reservas, id_reserva)` | Marca como cumplida |
| `cancelar_reserva(reservas, id_reserva)` | Cancela reserva |
| `obtener_cola_reservas(reservas, isbn)` | Obtiene cola ordenada |
| `vencer_reservas_expiradas(reservas)` | Vence reservas expiradas |

### 7. Reportes

| Función | Descripción |
|---------|-------------|
| `reporte_libros_mas_prestados(prestamos, catalogo, top)` | Top N libros |
| `reporte_usuarios_mas_activos(prestamos, usuarios, top)` | Top N usuarios |
| `reporte_libros_nunca_prestados(catalogo, prestamos)` | Libros sin préstamos |
| `reporte_prestamos_vencidos(prestamos, usuarios, catalogo)` | Préstamos vencidos |
| `reporte_multas_totales(multas, periodo)` | Estadísticas de multas |
| `reporte_ocupacion_biblioteca(catalogo, prestamos)` | Porcentaje de ocupación |

---

## 📊 Modelos de Datos

### Libro

```python
{
    "isbn": "9780140449136",           # 13 dígitos
    "titulo": "La Odisea",
    "autor": "Homero",
    "editorial": "Penguin Classics",
    "año": 1996,
    "categoria": "Ficción",            # Ver CATEGORIAS_VALIDAS
    "total_ejemplares": 5,
    "disponibles": 3,
    "ubicacion": "Estante A-12"
}
```

### Usuario

```python
{
    "id_usuario": "U001",              # Autogenerado
    "nombre": "Juan Pérez",
    "tipo": "Estudiante",              # Estudiante, Profesor, Personal
    "email": "juan@example.com",
    "telefono": "555-1234",
    "estado": "Activo",                # Activo, Suspendido
    "limite_prestamos": 3,             # Según tipo
    "fecha_registro": "2024-01-15"
}
```

### Préstamo

```python
{
    "id_prestamo": "P-000001",         # Autogenerado
    "id_usuario": "U001",
    "isbn_libro": "9780140449136",
    "fecha_prestamo": "2024-01-15",
    "fecha_devolucion_prevista": "2024-01-30",  # Según tipo de usuario
    "fecha_devolucion_real": "2024-02-02",      # null si activo
    "estado": "Devuelto",              # Activo, Devuelto, Vencido
    "multa": 1500.0,
    "dias_retraso": 3
}
```

### Multa

```python
{
    "id_multa": "M-000001",            # Autogenerado
    "id_usuario": "U001",
    "id_prestamo": "P-000001",
    "monto": 1500.0,                   # $500 por día
    "motivo": "Retraso en devolución",
    "dias_retraso": 3,
    "fecha_generacion": "2024-02-02",
    "estado": "Pendiente",             # Pendiente, Pagada
    "fecha_pago": "2024-02-05"         # null si pendiente
}
```

### Reserva

```python
{
    "id_reserva": "R-000001",          # Autogenerado
    "id_usuario": "U001",
    "isbn_libro": "9780140449136",
    "fecha_reserva": "2024-01-15",
    "fecha_vencimiento": "2024-01-22", # +7 días
    "estado": "Activa",                # Activa, Cumplida, Cancelada, Vencida
    "prioridad": 1                     # Posición en cola
}
```

---

## ⚙️ Configuración

### Constantes Configurables (líneas 27-54)

```python
# Períodos de préstamo (días)
PERIODOS_PRESTAMO = {
    "Estudiante": 15,
    "Profesor": 30,
    "Personal": 20
}

# Límites de préstamos simultáneos
LIMITES_PRESTAMO = {
    "Estudiante": 3,
    "Profesor": 5,
    "Personal": 2
}

# Configuración de multas
MULTA_POR_DIA = 500          # Pesos por día de retraso
MULTA_MAXIMA = 50000         # Multa máxima
DESCUENTO_ESTUDIANTE = 0.5   # 50% de descuento

# Categorías válidas
CATEGORIAS_VALIDAS = [
    "Ficción",
    "No Ficción",
    "Académico",
    "Referencia",
    "Infantil"
]

# Tipos de usuario
TIPOS_USUARIO = [
    "Estudiante",
    "Profesor",
    "Personal"
]
```

### Personalización

Para modificar períodos, límites o multas, edita las constantes al inicio de `main.py` y reinicia el sistema.

---

## 💡 Ejemplos de Uso

### Ejemplo 1: Flujo Completo de Préstamo

```
1. Agregar libro:
   - ISBN: 9780140449136
   - Título: La Odisea
   - 3 ejemplares

2. Registrar usuario:
   - Nombre: María García
   - Tipo: Estudiante
   - ID generado: U001

3. Realizar préstamo:
   - Usuario: U001
   - Libro: 9780140449136
   - Fecha devolución: 15 días después

4. Devolver libro:
   - Con 3 días de retraso
   - Multa generada: $750 (50% descuento estudiante)
```

### Ejemplo 2: Sistema de Reservas

```
1. Libro con 0 disponibles
2. Usuario intenta préstamo → Sistema ofrece reserva
3. Usuario crea reserva → Prioridad 1 en cola
4. Otro usuario devuelve el libro
5. Sistema notifica: "Hay 1 reserva pendiente"
6. Usuario con prioridad 1 retira el libro
7. Reserva se marca como "Cumplida"
```

### Ejemplo 3: Generación de Reportes

```
Menú Reportes → Opción 1 (Libros más prestados)
Ingrese top: 5

Resultado:
[REPORTE] TOP 5 LIBROS MÁS PRESTADOS:
   1. Cien años de soledad - Gabriel García Márquez
      Categoría: Ficción | Préstamos: 45
   2. El Quijote - Miguel de Cervantes
      Categoría: Ficción | Préstamos: 38
   ...
```

---

## ⚠️ Limitaciones y Consideraciones

### Limitaciones Técnicas

1. **Sin autenticación**: No hay sistema de login/contraseñas
2. **Sin concurrencia**: No maneja acceso simultáneo de múltiples usuarios
3. **Almacenamiento local**: Datos solo en JSON local (no base de datos)
4. **Sin interfaz gráfica**: Solo interfaz de línea de comandos
5. **Sin validación de integridad referencial**: Posible inconsistencia si se editan JSONs manualmente
6. **Salida ASCII**: Sin emojis para compatibilidad con Windows (cp1252)

### Consideraciones de Uso

1. **Backup manual**: Usar opción 7 del menú principal regularmente
2. **No editar JSONs directamente**: Usar siempre el sistema
3. **Python 3.10+**: No funcionará en versiones anteriores
4. **Codificación UTF-8**: Soporta caracteres especiales (tildes, ñ)
5. **Interrupciones**: Ctrl+C guarda datos automáticamente antes de salir

### Recomendaciones

- Crear backups antes de operaciones masivas
- Verificar IDs de préstamos antes de devolver
- Revisar reportes de vencidos regularmente
- Mantener actualizada la información de contacto de usuarios

---

## 🤝 Contribución

Este es un proyecto educativo de código abierto.

### Áreas de Mejora Sugeridas

- Implementar sistema de usuarios con contraseñas
- Agregar interfaz gráfica (tkinter/PyQt)
- Migrar a base de datos SQLite
- Agregar exportación de reportes a PDF/Excel
- Implementar sistema de notificaciones por email
- Agregar códigos de barras para libros
- Sistema de recomendaciones basado en historial
- API REST para integración con otros sistemas

---

## 📄 Licencia

Este proyecto es de uso **educativo** y está disponible para fines de aprendizaje.

---

## 📞 Soporte

Para preguntas sobre el proyecto:

- Revisar la documentación en `CLAUDE.md`
- Consultar la rúbrica de evaluación en `rubrica.md`
- Revisar los comentarios del código en `main.py`

---

## 📚 Documentación Adicional

- **CLAUDE.md**: Guía para Claude Code sobre arquitectura del proyecto
- **rubrica.md**: Criterios de evaluación del proyecto
- **Comentarios en código**: Más de 200 docstrings explicativas

---

## 🎓 Propósito Educativo

Este proyecto demuestra:

- Programación funcional pura en Python (sin clases POO)
- Manejo de archivos JSON con UTF-8
- Validaciones robustas sin expresiones regulares
- Manejo de fechas y cálculos temporales
- Estructuras de datos complejas (Dict, List)
- Menús interactivos con match/case (Python 3.10+)
- Manejo de errores sin excepciones personalizadas
- Persistencia de datos con múltiples archivos
- Generación automática de IDs únicos
- Sistemas de reportes y estadísticas
- Compatibilidad multiplataforma (Windows/Linux/Mac)

---

## 🏆 Características Destacadas

| Característica | Implementación |
|----------------|----------------|
| **Paradigma** | 100% Funcional (sin POO) |
| **Líneas de Código** | ~2,040 |
| **Funciones** | 80+ |
| **Validaciones** | 15+ tipos (sin regex) |
| **Menús** | 7 principales + submenús |
| **Persistencia** | 5 archivos CSV (UTF-8) |
| **Reportes** | 6 tipos diferentes |
| **Type Hints** | Completo |
| **Documentación** | Docstrings en todas las funciones |
| **Compatibilidad** | Windows/Linux/Mac |

---

**Versión del Sistema**: 1.0
**Última Actualización**: 2025
**Estado**: Completamente Funcional
**Formato de Datos**: CSV (UTF-8)

---

<div align="center">

**Desarrollado con 💻 como proyecto educativo de programación funcional en Python**

</div>