# ENUNCIADO DEL PROYECTO
## Sistema de Gestión de Biblioteca Escolar

---

## INFORMACIÓN GENERAL

**Título del Proyecto:** Sistema de Gestión de Biblioteca Escolar
**Lenguaje:** Python 3.10+
**Paradigma:** Programación Funcional (sin POO personalizada)
**Tipo de Proyecto:** Sistema de gestión completo con persistencia de datos
**Nivel:** Intermedio-Avanzado
**Duración Estimada:** 10 de desarrollo

---

## DESCRIPCIÓN DEL PROYECTO

Se requiere desarrollar un **sistema completo de gestión de biblioteca escolar** implementado en Python puro, utilizando exclusivamente el paradigma funcional (sin clases POO personalizadas). El sistema debe gestionar de manera integral el catálogo de libros, usuarios, préstamos, multas y reservas, con persistencia de datos en archivos CSV y capacidades avanzadas de reportes y estadísticas.

Este proyecto educativo tiene como objetivo demostrar conceptos avanzados de:
- Programación funcional en Python
- Manejo de datos estructurados con CSV
- Validaciones robustas sin expresiones regulares
- Arquitectura modular con separación de responsabilidades
- Manejo de estado sin clases ni objetos personalizados

---

## OBJETIVOS DE APRENDIZAJE

Al completar este proyecto, el estudiante será capaz de:

1. **Aplicar principios de programación funcional** utilizando solo funciones y estructuras de datos nativas
2. **Implementar validaciones robustas** sin utilizar expresiones regulares
3. **Gestionar persistencia de datos** mediante archivos CSV con UTF-8
4. **Diseñar sistemas complejos** con múltiples entidades interrelacionadas
5. **Crear interfaces de usuario** interactivas usando menús con `match/case`
6. **Generar reportes y estadísticas** a partir de datos almacenados
7. **Manejar lógica de negocio compleja** (fechas, multas, reservas, prioridades)
8. **Documentar código profesionalmente** con docstrings y type hints

---

## REQUISITOS TÉCNICOS

### Requisitos Obligatorios

#### 1. Lenguaje y Versión
- **Python 3.10 o superior** (requerido para uso de `match/case`)
- Solo biblioteca estándar de Python (sin dependencias externas)

#### 2. Paradigma de Programación
- **100% Programación Funcional**
- **NO se permite** crear clases personalizadas
- **NO se permite** usar programación orientada a objetos
- Solo funciones puras y estructuras de datos nativas: `dict`, `list`, `str`, `int`, `float`

#### 3. Restricciones Técnicas Específicas

**PROHIBIDO:**
- ❌ Usar expresiones regulares (`re` module)
- ❌ Usar `enumerate()` en loops
- ❌ Crear clases personalizadas
- ❌ Crear excepciones personalizadas
- ❌ Usar emojis en la salida (solo ASCII)
- ❌ Importar módulos externos (fuera de stdlib)

**OBLIGATORIO:**
- ✅ Validaciones con métodos de string (`.isdigit()`, `.count()`, `.split()`)
- ✅ Contadores manuales en loops (`i = 1`, `i += 1`)
- ✅ Menús con `match/case` (Python 3.10+)
- ✅ Encoding UTF-8 para archivos CSV
- ✅ Type hints en todas las funciones
- ✅ Docstrings en todas las funciones
- ✅ Mensajes ASCII: `[OK]`, `[ERROR]`, `[INFO]`, `[ADVERTENCIA]`
- ✅ Un solo archivo `main.py` (arquitectura monolítica)

#### 4. Persistencia de Datos
- 5 archivos CSV separados con codificación UTF-8
- Headers en cada archivo CSV
- Uso de `csv.DictReader` y `csv.DictWriter`
- Guardado automático al salir
- Sistema de backup con timestamp

---

## FUNCIONALIDADES REQUERIDAS

### 1. GESTIÓN DEL CATÁLOGO DE LIBROS (9 Historias de Usuario)

#### 1.1 Agregar Libro (HU-001)
- Registro con ISBN de 13 dígitos (validación estricta)
- Información completa: título, autor, editorial, año (1450-actual), categoría, ubicación
- Control de ejemplares totales y disponibles
- Validación de ISBN único (no duplicados)

#### 1.2 Buscar y Listar Libros (HU-002, HU-003, HU-004)
- Búsqueda por ISBN exacto
- Búsqueda por título parcial (case-insensitive)
- Listar catálogo completo con estadísticas
- Filtrado por categoría
- Filtrado por disponibilidad

#### 1.3 Gestión Avanzada (HU-005 a HU-009)
- Actualizar información de libro (excepto ISBN)
- Agregar ejemplares adicionales a libro existente
- Eliminar libro (solo si no tiene préstamos activos)
- Validaciones exhaustivas en todas las operaciones

**Categorías válidas:**
- Ficción
- No Ficción
- Académico
- Referencia
- Infantil

---

### 2. GESTIÓN DE USUARIOS (7 Historias de Usuario)

#### 2.1 Registro de Usuarios (HU-010)
- Tres tipos de usuario: Estudiante, Profesor, Personal
- ID autogenerado secuencial (U001, U002, U003...)
- Validación de email (sin regex, con métodos de string)
- Validación de teléfono (7-15 dígitos, permite guiones)
- Asignación automática de límites según tipo

**Límites por tipo de usuario:**
- Estudiante: 3 préstamos simultáneos, 15 días
- Profesor: 5 préstamos simultáneos, 30 días
- Personal: 2 préstamos simultáneos, 20 días

#### 2.2 Consulta y Gestión (HU-011 a HU-016)
- Buscar usuario por ID
- Listar usuarios por tipo
- Actualizar información de contacto
- Suspender usuario (bloquea nuevos préstamos)
- Reactivar usuario (solo si no tiene multas pendientes)
- Ver historial completo de usuario

**Estados de usuario:**
- Activo: puede realizar préstamos
- Suspendido: no puede realizar nuevos préstamos ni reservas

---

### 3. SISTEMA DE PRÉSTAMOS (6 Historias de Usuario)

#### 3.1 Realizar Préstamo (HU-017)
- ID autogenerado (P-000001, P-000002...)
- Validaciones previas:
  - Usuario debe existir y estar Activo
  - Libro debe existir y tener copias disponibles
  - Usuario no debe exceder su límite de préstamos
- Cálculo automático de fecha de devolución según tipo de usuario
- Decremento automático de disponibles

#### 3.2 Devolver Libro (HU-018)
- Cálculo de días de retraso
- Generación automática de multa si hay retraso
- Incremento de disponibles
- Notificación si hay reservas pendientes del libro
- Actualización de estado del préstamo

#### 3.3 Operaciones Adicionales (HU-019 a HU-022)
- Renovar préstamo (solo si no hay reservas)
- Listar préstamos activos
- Listar préstamos de un usuario específico
- Listar préstamos vencidos con multas estimadas

**Estados de préstamo:**
- Activo: préstamo vigente
- Devuelto: ya fue devuelto
- Vencido: activo pero pasó fecha de devolución

---

### 4. SISTEMA DE MULTAS (5 Historias de Usuario)

#### 4.1 Generación Automática (HU-023)
- ID autogenerado (M-000001, M-000002...)
- Cálculo: $500 por día de retraso
- Tope máximo: $50,000
- Descuento especial: Estudiantes 50% en primera multa
- Generación automática al devolver con retraso

#### 4.2 Gestión de Multas (HU-024 a HU-027)
- Consultar multas de usuario (pendientes y pagadas)
- Registrar pago de multa
- Listar todas las multas pendientes del sistema
- Estadísticas de multas por período

**Estados de multa:**
- Pendiente: no pagada
- Pagada: saldada

**Motivo de multa:**
- "Retraso en devolución"

---

### 5. SISTEMA DE RESERVAS (7 Historias de Usuario)

#### 5.1 Crear Reserva (HU-028)
- ID autogenerado (R-000001, R-000002...)
- Solo si libro tiene 0 disponibles
- Usuario no puede tener múltiples reservas del mismo libro
- Asignación automática de prioridad (posición en cola)
- Vencimiento automático a los 7 días

#### 5.2 Gestión de Reservas (HU-029 a HU-034)
- Notificación automática cuando libro está disponible
- Cumplir reserva (convertir en préstamo)
- Cancelar reserva
- Vencer reservas expiradas automáticamente
- Consultar cola de espera de un libro
- Listar reservas de un usuario

**Estados de reserva:**
- Activa: en espera
- Cumplida: convertida en préstamo
- Cancelada: cancelada manualmente
- Vencida: pasaron 7 días sin retirar

**Sistema de prioridades:**
- Prioridad 1: primera persona en la cola
- Prioridad 2, 3, 4...: orden de llegada
- Al cumplir/cancelar reserva, se reorganizan prioridades

---

### 6. REPORTES Y ESTADÍSTICAS (6 Historias de Usuario)

#### 6.1 Reportes de Libros (HU-035, HU-037)
- Top N libros más prestados
- Libros nunca prestados
- Estadísticas por categoría

#### 6.2 Reportes de Usuarios (HU-036)
- Top N usuarios más activos
- Comportamiento de préstamos
- Categorías preferidas por usuario

#### 6.3 Reportes Operativos (HU-038, HU-039, HU-040)
- Préstamos vencidos con detalles de contacto
- Ocupación de la biblioteca (porcentaje)
- Estadísticas de multas por período

**Períodos disponibles:**
- Último mes
- Últimos 3 meses
- Último año
- Todo el historial
- Rango personalizado

---

### 7. ADMINISTRACIÓN DEL SISTEMA (5 Historias de Usuario)

#### 7.1 Persistencia (HU-041, HU-042, HU-043)
- Guardar datos manualmente
- Crear backup con timestamp
- Restaurar datos desde backup

#### 7.2 Información del Sistema (HU-044, HU-045)
- Ver información general y estadísticas
- Salir del sistema (con guardado automático)

**Archivos de backup:**
- Formato: `backup_YYYYMMDD_HHMMSS/`
- Incluye los 5 archivos CSV
- Restauración con confirmación

---

## ESTRUCTURA DE DATOS

### Archivo: catalogo_libros.csv
```csv
isbn,titulo,autor,editorial,año,categoria,total_ejemplares,disponibles,ubicacion
9780140449136,La Odisea,Homero,Penguin Classics,1996,Ficción,5,3,Estante A-12
```

### Archivo: usuarios.csv
```csv
id_usuario,nombre,tipo,email,telefono,estado,limite_prestamos,fecha_registro
U001,Juan Pérez,Estudiante,juan@example.com,555-1234,Activo,3,2024-01-15
```

### Archivo: prestamos.csv
```csv
id_prestamo,id_usuario,isbn_libro,fecha_prestamo,fecha_devolucion_prevista,fecha_devolucion_real,estado,multa,dias_retraso
P-000001,U001,9780140449136,2024-01-15,2024-01-30,2024-02-02,Devuelto,1500.0,3
```

### Archivo: multas.csv
```csv
id_multa,id_usuario,id_prestamo,monto,motivo,dias_retraso,fecha_generacion,estado,fecha_pago
M-000001,U001,P-000001,1500.0,Retraso en devolución,3,2024-02-02,Pendiente,
```

### Archivo: reservas.csv
```csv
id_reserva,id_usuario,isbn_libro,fecha_reserva,fecha_vencimiento,estado,prioridad
R-000001,U001,9780140449136,2024-01-15,2024-01-22,Activa,1
```

---

## VALIDACIONES OBLIGATORIAS

### 1. Validación de ISBN
- Exactamente 13 dígitos numéricos
- Permite guiones pero valida solo dígitos
- Implementación: `isbn.replace('-', '')` + `isdigit()` + `len()`

### 2. Validación de Email
**Sin usar expresiones regulares:**
- Exactamente 1 arroba (`@`)
- Parte local máximo 64 caracteres
- Dominio con al menos un punto
- Extensión de dominio mínimo 2 caracteres
- Sin espacios
- Implementación: `.count('@')`, `.split('@')`, `.rsplit('.')`, verificaciones de longitud

### 3. Validación de Teléfono
- Entre 7 y 15 dígitos
- Permite guiones y espacios pero cuenta solo dígitos
- Implementación: filtrar dígitos con comprehension, verificar longitud

### 4. Validación de Fecha
- Formato: YYYY-MM-DD
- Fecha válida del calendario
- Implementación: `datetime.strptime(fecha, "%Y-%m-%d")`

### 5. Validación de Año
- Rango: 1450 hasta año actual
- Implementación: `datetime.now().year`

### 6. Validación de Enteros Positivos
- Solo dígitos
- Mayor que 0
- Implementación: `valor.isdigit()` y `int(valor) > 0`

---

## ARQUITECTURA DEL CÓDIGO

### Organización del Archivo main.py (~2,040 líneas)

```
1. IMPORTS Y CONSTANTES (líneas 1-63)
   - Imports de stdlib: csv, pathlib, datetime, typing
   - Constantes de configuración
   - Rutas de archivos
   - Límites y períodos por tipo de usuario

2. VALIDACIONES (líneas 64-136)
   - validar_isbn()
   - validar_email()
   - validar_telefono()
   - validar_fecha()
   - validar_anio()
   - validar_entero_positivo()
   - normalizar_texto()
   - buscar_insensible()

3. UTILIDADES DE FECHAS (líneas 137-165)
   - fecha_actual()
   - calcular_fecha_devolucion()
   - calcular_dias_retraso()
   - fecha_vencida()

4. PERSISTENCIA CSV (líneas 166-400+)
   - cargar_catalogo_csv()
   - guardar_catalogo_csv()
   - cargar_usuarios_csv()
   - guardar_usuarios_csv()
   - cargar_prestamos_csv()
   - guardar_prestamos_csv()
   - cargar_reservas_csv()
   - guardar_reservas_csv()
   - cargar_multas_csv()
   - guardar_multas_csv()

5. LÓGICA DE NEGOCIO - CATÁLOGO (líneas 400-600+)
   - agregar_libro()
   - buscar_libro()
   - buscar_por_titulo()
   - listar_catalogo()
   - actualizar_libro()
   - eliminar_libro()

6. LÓGICA DE NEGOCIO - USUARIOS (líneas 600-800+)
   - generar_id_usuario()
   - registrar_usuario()
   - buscar_usuario()
   - listar_usuarios()
   - actualizar_usuario()
   - suspender_usuario()
   - reactivar_usuario()

7. LÓGICA DE NEGOCIO - PRÉSTAMOS (líneas 800-1000+)
   - generar_id_prestamo()
   - realizar_prestamo()
   - devolver_libro()
   - renovar_prestamo()
   - listar_prestamos_activos()
   - listar_prestamos_vencidos()

8. LÓGICA DE NEGOCIO - MULTAS (líneas 1000-1200+)
   - generar_id_multa()
   - calcular_multa()
   - registrar_multa()
   - registrar_pago_multa()
   - listar_multas_pendientes()

9. LÓGICA DE NEGOCIO - RESERVAS (líneas 1200-1400+)
   - generar_id_reserva()
   - crear_reserva()
   - notificar_disponibilidad()
   - cumplir_reserva()
   - cancelar_reserva()
   - vencer_reservas_expiradas()
   - obtener_cola_reservas()

10. REPORTES Y ESTADÍSTICAS (líneas 1400-1600+)
    - reporte_libros_mas_prestados()
    - reporte_usuarios_mas_activos()
    - reporte_libros_nunca_prestados()
    - reporte_prestamos_vencidos()
    - reporte_multas_totales()
    - reporte_ocupacion_biblioteca()

11. INTERFAZ DE USUARIO - MENUS (líneas 1600-2000+)
    - menu_principal()
    - menu_catalogo()
    - menu_usuarios()
    - menu_prestamos()
    - menu_multas()
    - menu_reservas()
    - menu_reportes()
    - Funciones de input con validación

12. FUNCIÓN PRINCIPAL (líneas finales)
    - Inicialización del sistema
    - Carga de datos CSV
    - Bucle principal
    - Guardado automático al salir
    - Manejo de KeyboardInterrupt
```

---

## CRITERIOS DE EVALUACIÓN

### Distribución de Puntuación (100 puntos)

| Categoría | Peso | Puntos | Descripción |
|-----------|------|--------|-------------|
| **Funcionalidades Core** | 30% | 30 pts | Implementación completa de las 45 historias de usuario |
| **Validaciones y Robustez** | 20% | 20 pts | Validaciones exhaustivas sin regex, manejo de errores |
| **Persistencia de Datos** | 15% | 15 pts | Sistema CSV completo con guardado/carga/backup |
| **Arquitectura Funcional** | 15% | 15 pts | Paradigma funcional puro, sin clases ni OOP |
| **Lógica de Negocio** | 10% | 10 pts | Multas automáticas, reservas con prioridad, fechas |
| **Reportes y Estadísticas** | 5% | 5 pts | 6 reportes funcionales con datos precisos |
| **Calidad del Código** | 3% | 3 pts | Type hints, docstrings, nombres descriptivos |
| **Experiencia de Usuario** | 2% | 2 pts | Menús claros, mensajes informativos, navegación |

---

### CATEGORÍA 1: Funcionalidades Core (30 puntos)

#### Gestión de Catálogo (8 puntos)
- [ ] Agregar libro con validaciones (2 pts)
- [ ] Buscar por ISBN y título (2 pts)
- [ ] Listar y filtrar catálogo (2 pts)
- [ ] Actualizar y eliminar libros (2 pts)

#### Gestión de Usuarios (6 puntos)
- [ ] Registrar usuario con ID autogenerado (2 pts)
- [ ] Buscar y listar usuarios (2 pts)
- [ ] Suspender/reactivar con validaciones (2 pts)

#### Sistema de Préstamos (8 puntos)
- [ ] Realizar préstamo con todas las validaciones (3 pts)
- [ ] Devolver libro con cálculo de multa (3 pts)
- [ ] Renovar y listar préstamos (2 pts)

#### Sistema de Multas (4 puntos)
- [ ] Generación automática con descuentos (2 pts)
- [ ] Gestión de pagos y reportes (2 pts)

#### Sistema de Reservas (4 puntos)
- [ ] Crear reserva con prioridades (2 pts)
- [ ] Cumplir/cancelar y gestionar cola (2 pts)

---

### CATEGORÍA 2: Validaciones y Robustez (20 puntos)

#### Validaciones sin Regex (10 puntos)
- [ ] ISBN: 13 dígitos exactos (2 pts)
- [ ] Email: validación completa sin regex (2 pts)
- [ ] Teléfono: 7-15 dígitos (2 pts)
- [ ] Fecha: formato YYYY-MM-DD válido (2 pts)
- [ ] Año: 1450 a actual (2 pts)

#### Manejo de Errores (10 puntos)
- [ ] Sin excepciones personalizadas (2 pts)
- [ ] Return None en errores (2 pts)
- [ ] Mensajes informativos ASCII (2 pts)
- [ ] Validación de datos relacionados (2 pts)
- [ ] Prevención de inconsistencias (2 pts)

---

### CATEGORÍA 3: Persistencia de Datos (15 puntos)

#### Sistema CSV (9 puntos)
- [ ] 5 archivos CSV con headers (3 pts)
- [ ] Encoding UTF-8 correcto (2 pts)
- [ ] DictReader/DictWriter (2 pts)
- [ ] Carga correcta al inicio (2 pts)

#### Backup y Guardado (6 puntos)
- [ ] Guardado automático al salir (2 pts)
- [ ] Backup con timestamp (2 pts)
- [ ] Restauración funcional (2 pts)

---

### CATEGORÍA 4: Arquitectura Funcional (15 puntos)

#### Paradigma Funcional Puro (9 puntos)
- [ ] Sin clases personalizadas (3 pts)
- [ ] Solo dict/list nativos (2 pts)
- [ ] Funciones puras separadas (2 pts)
- [ ] Sin estado global mutable (2 pts)

#### Separación de Responsabilidades (6 puntos)
- [ ] Validaciones separadas (2 pts)
- [ ] Lógica de negocio separada de UI (2 pts)
- [ ] Persistencia en funciones dedicadas (2 pts)

---

### CATEGORÍA 5: Lógica de Negocio (10 puntos)

#### Multas Automáticas (4 puntos)
- [ ] Cálculo correcto: $500/día, max $50k (2 pts)
- [ ] Descuento estudiantes 50% primera multa (2 pts)

#### Reservas con Prioridad (3 puntos)
- [ ] Sistema de prioridades funcional (2 pts)
- [ ] Vencimiento automático 7 días (1 pt)

#### Gestión de Fechas (3 puntos)
- [ ] Cálculo correcto por tipo de usuario (2 pts)
- [ ] Cálculo de días de retraso (1 pt)

---

### CATEGORÍA 6: Reportes y Estadísticas (5 puntos)

- [ ] Top N libros más prestados (1 pt)
- [ ] Top N usuarios más activos (1 pt)
- [ ] Libros nunca prestados (1 pt)
- [ ] Préstamos vencidos detallados (1 pt)
- [ ] Estadísticas de multas y ocupación (1 pt)

---

### CATEGORÍA 7: Calidad del Código (3 puntos)

- [ ] Type hints en todas las funciones (1 pt)
- [ ] Docstrings descriptivos (1 pt)
- [ ] Nombres de variables/funciones claros (1 pt)

---

### CATEGORÍA 8: Experiencia de Usuario (2 puntos)

- [ ] Menús con match/case (1 pt)
- [ ] Mensajes ASCII informativos (1 pt)

---

## USO DE INTELIGENCIA ARTIFICIAL

### ¿Se Permite el Uso de IA?

**SÍ, se permite y se fomenta el uso de herramientas de IA** para el desarrollo de este proyecto, incluyendo pero no limitado a:

- ChatGPT
- Claude (Claude Code)
- GitHub Copilot
- Cursor AI
- Tabnine
- Otras herramientas de asistencia de código

### Condiciones de Uso

#### ✅ PERMITIDO:

1. **Generación de código** con asistentes de IA
2. **Debugging** con ayuda de IA
3. **Optimización** de funciones existentes
4. **Documentación** (docstrings, comentarios)
5. **Explicaciones** de conceptos y soluciones
6. **Refactoring** guiado por IA
7. **Generación de datos de prueba**
8. **Consultas sobre mejores prácticas**

#### ⚠️ RESPONSABILIDADES DEL ESTUDIANTE:

1. **Comprender el código generado**
   - Debe poder explicar cada función implementada
   - Debe entender la lógica de negocio
   - Debe ser capaz de modificar el código generado

2. **Verificar restricciones técnicas**
   - Asegurar que NO se usen expresiones regulares
   - Verificar que NO se use `enumerate()`
   - Confirmar que NO se creen clases personalizadas
   - Validar que se use `match/case` en menús

3. **Validar funcionalidad**
   - Probar todas las funciones exhaustivamente
   - Verificar que cumplan con las historias de usuario
   - Asegurar que las validaciones funcionen correctamente

4. **Adaptar a las especificaciones**
   - La IA puede generar código que no cumpla las restricciones
   - El estudiante debe modificar el código para cumplir requisitos
   - Ejemplo: Si IA usa regex, debe reimplementar con métodos de string

### Evaluación con Uso de IA

Durante la defensa del proyecto, el estudiante debe demostrar:

1. **Conocimiento profundo** del código implementado
2. **Capacidad de modificación** en vivo
3. **Comprensión de decisiones** arquitectónicas
4. **Habilidad de debugging** sin asistencia de IA

**Ejemplos de preguntas en defensa:**
- "¿Por qué esta función devuelve None en caso de error?"
- "¿Cómo funciona la validación de email sin regex?"
- "Modifique la multa para que sea $600 por día"
- "Agregue un nuevo tipo de usuario 'Invitado' con límite 1"

---

### Documentación Obligatoria del Uso de IA

Para promover **transparencia académica**, **reflexión metacognitiva** y **aprendizaje profundo**, todos los estudiantes deben entregar DOS archivos de documentación junto con el proyecto:

#### 📄 Archivo 1: `ai_declaration.md` (Declaración de Uso de IA)

Este archivo documenta **qué código fue generado por IA** y **cómo se modificó**.

**Estructura obligatoria:**


# 🤖 Declaración de Uso de IA 🤖

1. He utilizado herramientas de IA en este entregable: [✅ Sí / ❌ No]

2. Herramienta(s) utilizada(s):
   - [Nombre de la herramienta y versión]

3. Partes del entregable generadas por IA (ficheros/funciones/fragmentos de código):
   - [Lista específica de funciones/secciones generadas]
   - Ejemplo: "Función `validar_email` (versión inicial)"
   - Ejemplo: "Esquema inicial de funciones `cargar_catalogo_csv`, `guardar_catalogo_csv`"

4. Modificaciones realizadas sobre la salida de la IA:
   - [Describir cambios específicos y el MOTIVO de cada cambio]
   - Ejemplo: "Se reemplazó el manejo de excepciones por diccionarios de error. **Motivo:** Las excepciones no cumplen con la restricción del proyecto."
   - Ejemplo: "Se eliminó el uso de `re.match()` y se reimplementó con `.count()` y `.split()`. **Motivo:** No se permite usar regex."

5. Fecha y enlace a la captura de la conversación o archivo con la salida original de la IA:
   - Fecha: [YYYY-MM-DD]
   - Enlace/Archivo: [Incluir screenshot o archivo de texto con la conversación completa]

6. Consideraciones éticas (opcional):
   - [Reflexión sobre el uso de IA y la originalidad del trabajo]
```

**Nivel de detalle esperado:**
- ❌ **Incorrecto:** "La IA generó el código"
- ✅ **Correcto:** "ChatGPT generó las funciones `validar_isbn`, `validar_email` y `cargar_catalogo_csv` (versión inicial). Se modificó `validar_email` para añadir validación de longitud del dominio y se corrigió `cargar_catalogo_csv` para usar encoding UTF-8."

---

#### 📄 Archivo 2: `metacognition.md` (Informe de Metacognición)

Este archivo documenta **el proceso de aprendizaje** y **reflexión crítica** sobre el trabajo realizado.

**Estructura obligatoria:**


# 🤔 Informe de Metacognición 🤔

## 1. 🎯 Objetivo del entregable
[Describir en 2-3 párrafos qué se debía lograr con este proyecto]

## 2. 👣 Pasos realizados (herramientas, recursos, tiempo invertido)
1. [Paso 1 con herramientas específicas y tiempo]
   - Ejemplo: "Investigación sobre estructuras de datos (2 horas): Consulté la documentación de Python sobre dict y list."
2. [Paso 2]
3. [Etc.]

## 3. 🤯 Dificultades encontradas y cómo se resolvieron
- **Dificultad 1:** [Descripción detallada]
  - **¿Por qué fue difícil?:** [Explicación]
  - **¿Cómo se resolvió?:** [Solución específica]
  - **Estrategias utilizadas:** [Debugging, búsqueda en Stack Overflow, experimentación, etc.]

## 4. 🤖 Si usé IA: prompt(s) usados, salida recibida y cambios realizados

### Prompt 1:
- **Prompt:** "[Texto exacto del prompt]"
- **Salida (resumen):** "[Resumen de lo que generó la IA]"
- **Modificaciones:** "[Cambios específicos realizados]"
- **Efectividad del prompt:** "[¿Funcionó bien? ¿Qué se podría mejorar?]"

### Prompt 2:
[Repetir estructura]

## 5. 🎓 Qué aprendí de esta actividad
- [Lista de aprendizajes específicos, no generales]
- Ejemplo correcto: "Aprendí que la validación de emails sin regex requiere usar `.count('@')`, `.split()` y validar cada parte por separado."
- Ejemplo incorrecto: "Aprendí sobre Python." (demasiado general)

### ¿Cómo afectó el uso de IA mi aprendizaje?
[Reflexión sobre si la IA aceleró/dificultó el aprendizaje, si generó nuevas preguntas, etc.]

## 6. 🤔 Consideraciones éticas (opcional)
[Reflexión sobre la autoría del código, transparencia, y uso responsable de IA]
```

**Nivel de detalle esperado:**
- ❌ **Incorrecto:** "Tuve problemas con las validaciones."
- ✅ **Correcto:** "La validación de email fue difícil porque la IA generó código con regex y tuve que reimplementarlo. Investigué en la documentación de Python los métodos `.count()` y `.split()`, y diseñé una solución que valida cada parte del email por separado: local (max 64 chars), arroba (exactamente 1), dominio (debe tener punto), y extensión (mínimo 2 chars)."

---

### Propósito de los Archivos de Documentación

Estos archivos buscan:

1. **Transparencia total:** Saber exactamente qué código es original vs. generado por IA
2. **Aprendizaje profundo:** Reflexionar sobre el proceso, no solo el resultado
3. **Pensamiento crítico:** Analizar la efectividad de los prompts y las limitaciones de la IA
4. **Evaluación justa:** Permitir al evaluador entender el nivel de comprensión real
5. **Honestidad académica:** Promover la integridad sin penalizar el uso de herramientas modernas

**Importante:** El uso de IA **NO reduce la calificación** si está bien documentado. Lo que se evalúa es:
- ✅ La capacidad de modificar el código generado
- ✅ La comprensión profunda del código final
- ✅ La reflexión crítica sobre el proceso
- ✅ La habilidad de explicar decisiones

**Penalizaciones:**
- ❌ No entregar `ai_declaration.md` o `metacognition.md` → -10 puntos
- ❌ Documentación superficial o genérica → -5 puntos
- ❌ No poder explicar el código en la defensa → Hasta -30 puntos

---

## ENTREGABLES

### 1. Código Fuente
- [ ] `main.py` (~2,040 líneas)
- [ ] Código funcional y ejecutable
- [ ] Cumple todas las restricciones técnicas

### 2. Archivos de Datos (se generan automáticamente)
- [ ] `data/catalogo_libros.csv`
- [ ] `data/usuarios.csv`
- [ ] `data/prestamos.csv`
- [ ] `data/multas.csv`
- [ ] `data/reservas.csv`

### 3. Documentación
- [ ] `README.md` (680+ líneas)
- [ ] `HISTORIAS_USUARIO.md` (1,600+ líneas)
- [ ] `CLAUDE.md` (documentación técnica)
- [ ] Este `enunciado.md`
- [ ] **`ai_declaration.md`** (Declaración de uso de IA - OBLIGATORIO)
- [ ] **`metacognition.md`** (Informe de metacognición - OBLIGATORIO)

### 4. Datos de Prueba
- [ ] Al menos 10 libros en el catálogo
- [ ] Al menos 5 usuarios (mix de tipos)
- [ ] Al menos 5 préstamos (activos y devueltos)
- [ ] Al menos 2 multas (pendiente y pagada)
- [ ] Al menos 2 reservas (activas)

### 5. Evidencia de Pruebas
- [ ] Screenshots del menú principal
- [ ] Screenshots de operaciones exitosas
- [ ] Screenshots de validaciones funcionando
- [ ] Screenshots de reportes generados

---

## INSTALACIÓN Y EJECUCIÓN

### Requisitos Previos
```bash
# Verificar versión de Python
python --version  # Debe ser 3.10 o superior
```

### Ejecución
```bash
# Clonar o descargar el proyecto
cd Nofunciona-main

# Ejecutar el sistema
python main.py
```

### Comandos de Desarrollo
```bash
# Verificar sintaxis
python -m py_compile main.py

# Probar importación
python -c "import main"

# Resetear datos (testing)
# Windows:
del /Q data\*.csv

# Linux/Mac:
rm -f data/*.csv
```

---

## REFERENCIAS Y RECURSOS

### Documentación Oficial de Python
- [Python 3.10+ match/case](https://docs.python.org/3/whatsnew/3.10.html#pep-634-structural-pattern-matching)
- [csv module](https://docs.python.org/3/library/csv.html)
- [datetime module](https://docs.python.org/3/library/datetime.html)
- [pathlib module](https://docs.python.org/3/library/pathlib.html)
- [Type hints](https://docs.python.org/3/library/typing.html)

### Archivos del Proyecto
- `README.md`: Guía completa de uso del sistema
- `HISTORIAS_USUARIO.md`: 45 historias de usuario detalladas
- `CLAUDE.md`: Especificaciones técnicas para desarrollo
- `rubrica.md`: Criterios de evaluación detallados

---

## PREGUNTAS FRECUENTES

### 1. ¿Puedo usar clases de la biblioteca estándar?
**SÍ.** Se pueden usar clases nativas como `datetime`, `Path`, etc. La restricción es NO crear clases personalizadas.

### 2. ¿Puedo usar excepciones estándar?
**SÍ.** Puedes capturar `ValueError`, `FileNotFoundError`, etc. NO puedes crear excepciones personalizadas.

### 3. ¿Por qué no se permiten expresiones regulares?
Para demostrar validaciones alternativas con métodos de string, una habilidad fundamental de programación.

### 4. ¿Por qué un solo archivo main.py?
Para practicar organización de código a gran escala sin módulos, una restricción educativa.

### 5. ¿Qué hago si la IA genera código con regex?
Debes reimplementar esa parte usando solo métodos de string. Ver sección de validaciones.

### 6. ¿Puedo agregar funcionalidades extra?
Sí, siempre que no rompas las restricciones técnicas y cumplas todos los requisitos obligatorios primero.

### 7. ¿Cómo manejo None en lugar de excepciones?
```python
def buscar_libro(catalogo, isbn):
    if isbn not in catalogo:
        print("[ERROR] Libro no encontrado")
        return None
    return catalogo[isbn]

# Uso:
libro = buscar_libro(catalogo, "123")
if libro is None:
    # Manejar error
    return
# Continuar con libro
```

### 8. ¿Cómo validar email sin regex?
```python
def validar_email(email):
    if email.count('@') != 1:
        return False
    local, dominio = email.split('@')
    if not local or len(local) > 64:
        return False
    if '.' not in dominio:
        return False
    partes = dominio.rsplit('.', 1)
    if len(partes) != 2 or len(partes[1]) < 2:
        return False
    return ' ' not in email
```

---

## CRONOGRAMA SUGERIDO

| Semana | Actividad | Horas |
|--------|-----------|-------|
| 1 | Estructura base + Validaciones + Persistencia CSV | 8-10 |
| 2 | Gestión de Catálogo + Gestión de Usuarios | 10-12 |
| 3 | Sistema de Préstamos + Sistema de Multas | 10-12 |
| 4 | Sistema de Reservas + Reportes | 8-10 |
| 5 | Testing completo + Documentación + Refinamiento | 6-8 |
| 6 | Preparación de defensa + Datos de prueba | 4-6 |

**Total estimado:** 46-58 horas

---

## CONTACTO Y SOPORTE

Para consultas sobre el proyecto:
- Revisar `README.md` para uso del sistema
- Revisar `HISTORIAS_USUARIO.md` para especificaciones funcionales
- Revisar `CLAUDE.md` para detalles técnicos de implementación
- Revisar este `enunciado.md` para requisitos de evaluación

---

**Versión del Enunciado:** 1.0
**Fecha:** Enero 2025
**Estado:** Activo
**Uso de IA:** Permitido con responsabilidad

---



**¡Éxito con tu proyecto!**

Este es un desafío completo que demuestra dominio de programación funcional,
manejo de datos, validaciones robustas y desarrollo de sistemas complejos en Python.


