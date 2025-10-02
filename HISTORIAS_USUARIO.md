# Historias de Usuario - Sistema de Gestión de Biblioteca Escolar

## Índice

1. [Gestión de Catálogo de Libros](#1-gestión-de-catálogo-de-libros)
2. [Gestión de Usuarios](#2-gestión-de-usuarios)
3. [Gestión de Préstamos](#3-gestión-de-préstamos)
4. [Gestión de Multas](#4-gestión-de-multas)
5. [Gestión de Reservas](#5-gestión-de-reservas)
6. [Reportes y Estadísticas](#6-reportes-y-estadísticas)
7. [Administración del Sistema](#7-administración-del-sistema)

---

## 1. Gestión de Catálogo de Libros

### HU-001: Agregar Libro al Catálogo

**Como** bibliotecario
**Quiero** agregar nuevos libros al catálogo
**Para** mantener actualizado el inventario de la biblioteca

**Criterios de Aceptación:**
- El sistema solicita ISBN de 13 dígitos (permite guiones)
- El sistema valida que el ISBN sea numérico y tenga exactamente 13 dígitos
- El sistema solicita título, autor, editorial, año de publicación (1450-actual)
- El sistema permite seleccionar categoría de una lista predefinida (Ficción, No Ficción, Académico, Referencia, Infantil)
- El sistema solicita cantidad total de ejemplares (número positivo)
- El sistema permite ingresar ubicación física opcional
- El sistema inicializa "disponibles" igual a "total_ejemplares"
- El sistema valida que no exista un libro con el mismo ISBN
- El sistema muestra mensaje "[OK] Libro agregado exitosamente" al finalizar
- El sistema rechaza ISBN duplicados con mensaje "[ERROR] El ISBN ya existe"

**Datos de Prueba:**
```
ISBN: 9788420412146
Título: Cien Años de Soledad
Autor: Gabriel García Márquez
Editorial: Alfaguara
Año: 1967
Categoría: Ficción
Ejemplares: 5
Ubicación: Estante A-12
```

---

### HU-002: Buscar Libro por ISBN

**Como** bibliotecario
**Quiero** buscar un libro específico por su ISBN
**Para** consultar rápidamente su información y disponibilidad

**Criterios de Aceptación:**
- El sistema solicita ISBN (13 dígitos)
- El sistema valida formato del ISBN
- Si existe, muestra toda la información del libro:
  - ISBN, título, autor, editorial, año, categoría
  - Total de ejemplares y disponibles
  - Ubicación física
- Si no existe, muestra "[INFO] Libro no encontrado"
- El sistema muestra el porcentaje de disponibilidad

**Escenarios:**
1. **Libro existe y tiene copias disponibles**: Muestra info completa + "X de Y disponibles (Z%)"
2. **Libro existe sin copias disponibles**: Muestra info + "0 disponibles - Agotado"
3. **ISBN no existe**: Mensaje informativo sin error crítico

---

### HU-003: Buscar Libros por Título

**Como** bibliotecario
**Quiero** buscar libros por título parcial
**Para** encontrar libros cuando no recuerdo el título completo

**Criterios de Aceptación:**
- El sistema permite búsqueda case-insensitive
- El sistema acepta búsqueda por título parcial
- El sistema muestra todos los resultados que contengan el texto buscado
- Para cada resultado muestra: ISBN, título completo, autor, disponibilidad
- Si no hay resultados, muestra "[INFO] No se encontraron libros"
- Los resultados se numeran para facilitar identificación
- El sistema muestra cantidad total de resultados encontrados

**Ejemplo:**
```
Buscar: "cien"
Resultados:
1. [9788420412146] Cien Años de Soledad - Gabriel García Márquez (3/5 disponibles)
2. [9788437604947] Cien Sonetos de Amor - Pablo Neruda (2/2 disponibles)

Total: 2 libros encontrados
```

---

### HU-004: Listar Catálogo Completo

**Como** bibliotecario
**Quiero** ver el listado completo de libros
**Para** tener una visión general del inventario

**Criterios de Aceptación:**
- El sistema muestra todos los libros del catálogo
- Para cada libro muestra: ISBN, título, autor, categoría, disponibilidad
- Los libros se listan ordenados por ISBN
- El sistema muestra contador total de libros
- El sistema muestra estadísticas generales:
  - Total de libros diferentes
  - Total de ejemplares
  - Total de ejemplares disponibles
  - Porcentaje de ocupación
- Si el catálogo está vacío, muestra "[INFO] El catálogo está vacío"

---

### HU-005: Filtrar Libros por Categoría

**Como** bibliotecario
**Quiero** filtrar libros por categoría
**Para** encontrar rápidamente libros de un tipo específico

**Criterios de Aceptación:**
- El sistema muestra lista de categorías disponibles:
  1. Ficción
  2. No Ficción
  3. Académico
  4. Referencia
  5. Infantil
- El usuario selecciona categoría por número
- El sistema muestra solo libros de la categoría seleccionada
- Muestra contador de libros en esa categoría
- Si no hay libros en la categoría, muestra mensaje informativo
- Formato similar al listado completo

---

### HU-006: Filtrar Libros Disponibles

**Como** bibliotecario
**Quiero** ver solo los libros con ejemplares disponibles
**Para** saber qué puedo prestar en este momento

**Criterios de Aceptación:**
- El sistema muestra solo libros donde "disponibles > 0"
- Muestra información completa de cada libro disponible
- Ordena por cantidad disponible (mayor a menor)
- Muestra contador total de títulos disponibles
- Si no hay libros disponibles, muestra "[INFO] No hay libros disponibles actualmente"

---

### HU-007: Actualizar Información de Libro

**Como** bibliotecario
**Quiero** actualizar la información de un libro existente
**Para** corregir errores o actualizar datos

**Criterios de Aceptación:**
- El sistema solicita ISBN del libro a actualizar
- El sistema verifica que el libro exista
- El sistema muestra información actual del libro
- El sistema permite modificar:
  - Título
  - Autor
  - Editorial
  - Año de publicación
  - Categoría
  - Ubicación física
- El sistema NO permite modificar:
  - ISBN (clave primaria)
  - Total de ejemplares (usar opción específica)
  - Disponibles (se calcula automáticamente)
- El sistema valida cada campo modificado
- Muestra "[OK] Libro actualizado exitosamente"

**Restricciones:**
- No se puede cambiar el ISBN
- Los cambios no afectan préstamos activos
- La categoría debe ser válida

---

### HU-008: Agregar Ejemplares a Libro Existente

**Como** bibliotecario
**Quiero** agregar ejemplares adicionales a un libro existente
**Para** incrementar el inventario de títulos populares

**Criterios de Aceptación:**
- El sistema solicita ISBN del libro
- El sistema muestra información actual del libro
- El sistema solicita cantidad de ejemplares a agregar (número positivo)
- El sistema incrementa "total_ejemplares" y "disponibles" con la cantidad ingresada
- El sistema muestra totales actualizados
- El sistema valida que la cantidad sea un número entero positivo
- Muestra "[OK] Se agregaron X ejemplares. Total: Y"

**Ejemplo:**
```
Libro actual: Cien Años de Soledad
Total: 5 | Disponibles: 2

Agregar: 3 ejemplares

Resultado:
Total: 8 | Disponibles: 5
[OK] Se agregaron 3 ejemplares. Total actual: 8
```

---

### HU-009: Eliminar Libro del Catálogo

**Como** bibliotecario
**Quiero** eliminar un libro del catálogo
**Para** mantener el inventario actualizado y sin libros obsoletos

**Criterios de Aceptación:**
- El sistema solicita ISBN del libro a eliminar
- El sistema verifica que el libro exista
- El sistema muestra información del libro
- **El sistema verifica que NO existan préstamos activos del libro**
- Si hay préstamos activos, muestra "[ERROR] No se puede eliminar. Hay X préstamos activos"
- Si no hay préstamos activos, solicita confirmación
- El usuario debe escribir "CONFIRMAR" para proceder
- Al confirmar, el sistema elimina el libro permanentemente
- Muestra "[OK] Libro eliminado del catálogo"
- Si se cancela, muestra "[INFO] Eliminación cancelada"

**Validaciones Críticas:**
- No permitir eliminación si existen préstamos activos
- Requiere confirmación explícita
- La eliminación es permanente

---

## 2. Gestión de Usuarios

### HU-010: Registrar Nuevo Usuario

**Como** bibliotecario
**Quiero** registrar nuevos usuarios en el sistema
**Para** que puedan utilizar los servicios de la biblioteca

**Criterios de Aceptación:**
- El sistema solicita nombre completo (no vacío)
- El sistema solicita tipo de usuario:
  1. Estudiante (límite: 3 préstamos, período: 15 días)
  2. Profesor (límite: 5 préstamos, período: 30 días)
  3. Personal (límite: 2 préstamos, período: 20 días)
- El sistema solicita email con validación de formato:
  - Exactamente 1 arroba (@)
  - Parte local máximo 64 caracteres
  - Dominio con al menos un punto
  - Extensión de dominio mínimo 2 caracteres
  - Sin espacios
- El sistema solicita teléfono (7-15 dígitos, permite guiones/espacios)
- El sistema genera ID único autoincremental (U001, U002, ...)
- El sistema asigna límite de préstamos según tipo
- El sistema asigna estado "Activo" por defecto
- El sistema registra fecha actual como fecha de registro
- Muestra "[OK] Usuario registrado con ID: UXXX"

**Datos de Prueba:**
```
Nombre: María García Pérez
Tipo: Estudiante
Email: maria.garcia@ejemplo.com
Teléfono: 555-1234567
```

**Resultado:**
```
ID generado: U001
Límite de préstamos: 3
Estado: Activo
[OK] Usuario registrado exitosamente
```

---

### HU-011: Buscar Usuario por ID

**Como** bibliotecario
**Quiero** buscar un usuario por su ID
**Para** consultar su información y estado

**Criterios de Aceptación:**
- El sistema solicita ID de usuario (formato UXXX)
- El sistema valida formato del ID
- Si existe, muestra información completa:
  - ID, nombre, tipo de usuario
  - Email y teléfono
  - Estado (Activo/Suspendido)
  - Límite de préstamos
  - Fecha de registro
  - Estadísticas de uso (préstamos activos, multas pendientes)
- Si no existe, muestra "[INFO] Usuario no encontrado"
- Muestra botón para ver historial de préstamos

---

### HU-012: Listar Usuarios por Tipo

**Como** bibliotecario
**Quiero** ver usuarios filtrados por tipo
**Para** gestionar grupos específicos (estudiantes, profesores, personal)

**Criterios de Aceptación:**
- El sistema muestra opciones:
  1. Estudiantes
  2. Profesores
  3. Personal
  4. Todos
- El usuario selecciona tipo por número
- El sistema muestra usuarios del tipo seleccionado
- Para cada usuario muestra: ID, nombre, email, estado, préstamos activos
- Muestra contador total por tipo
- Ordena alfabéticamente por nombre
- Si no hay usuarios del tipo, muestra mensaje informativo

---

### HU-013: Actualizar Información de Usuario

**Como** bibliotecario
**Quiero** actualizar datos de un usuario
**Para** mantener la información de contacto actualizada

**Criterios de Aceptación:**
- El sistema solicita ID del usuario
- El sistema verifica que el usuario exista
- El sistema muestra información actual
- El sistema permite modificar:
  - Nombre completo
  - Email (con validación)
  - Teléfono (con validación)
  - Tipo de usuario (actualiza límite automáticamente)
- El sistema NO permite modificar:
  - ID de usuario
  - Estado (usar opción de suspender/reactivar)
  - Fecha de registro
- El sistema valida cada campo modificado
- Muestra "[OK] Usuario actualizado exitosamente"

**Nota:** Si se cambia el tipo de usuario, el límite de préstamos se actualiza, pero NO afecta préstamos activos existentes.

---

### HU-014: Suspender Usuario

**Como** bibliotecario
**Quiero** suspender un usuario
**Para** impedir que realice nuevos préstamos por incumplimientos

**Criterios de Aceptación:**
- El sistema solicita ID del usuario
- El sistema verifica que el usuario exista
- El sistema muestra estado actual del usuario
- Si está Activo:
  - Solicita confirmación para suspender
  - Muestra advertencia de préstamos activos (si existen)
  - Al confirmar, cambia estado a "Suspendido"
  - Muestra "[OK] Usuario suspendido"
- Si ya está Suspendido, muestra "[INFO] El usuario ya está suspendido"
- Un usuario suspendido NO puede:
  - Realizar nuevos préstamos
  - Hacer nuevas reservas
- Un usuario suspendido SÍ puede:
  - Devolver libros prestados
  - Pagar multas

**Impacto:**
- No afecta préstamos activos
- No cancela reservas existentes
- Bloquea nuevos préstamos/reservas

---

### HU-015: Reactivar Usuario Suspendido

**Como** bibliotecario
**Quiero** reactivar un usuario suspendido
**Para** permitirle volver a usar los servicios de la biblioteca

**Criterios de Aceptación:**
- El sistema solicita ID del usuario
- El sistema verifica que el usuario exista
- El sistema muestra estado actual y razón de suspensión (si aplica)
- Si está Suspendido:
  - El sistema verifica que NO tenga multas pendientes
  - Si tiene multas pendientes, muestra "[ERROR] Usuario tiene multas pendientes. Total: $XXXX"
  - Si no tiene multas, solicita confirmación
  - Al confirmar, cambia estado a "Activo"
  - Muestra "[OK] Usuario reactivado"
- Si ya está Activo, muestra "[INFO] El usuario ya está activo"

**Validación Crítica:**
- No permitir reactivación con multas pendientes
- Usuario debe estar en regla para reactivar

---

### HU-016: Ver Historial de Usuario

**Como** bibliotecario
**Quiero** ver el historial completo de un usuario
**Para** conocer su comportamiento de préstamos

**Criterios de Aceptación:**
- El sistema solicita ID del usuario
- El sistema muestra resumen del usuario:
  - Información básica
  - Estado actual
  - Estadísticas generales
- El sistema muestra:
  - **Préstamos Activos**: Libros actualmente prestados con fechas de devolución
  - **Préstamos Históricos**: Todos los préstamos previos (devueltos)
  - **Multas**: Multas pendientes y pagadas
  - **Reservas**: Reservas activas y su estado
- Para cada préstamo muestra:
  - ID de préstamo, libro, fecha de préstamo
  - Fecha de devolución prevista/real
  - Estado (Activo/Devuelto/Vencido)
  - Días de retraso (si aplica)
  - Multa generada (si aplica)
- Muestra estadísticas:
  - Total de préstamos realizados
  - Préstamos a tiempo / con retraso
  - Total de multas acumuladas
  - Comportamiento general (Excelente/Bueno/Regular/Malo)

---

## 3. Gestión de Préstamos

### HU-017: Realizar Nuevo Préstamo

**Como** bibliotecario
**Quiero** registrar un préstamo de libro
**Para** controlar qué libros están prestados y a quién

**Criterios de Aceptación:**
- El sistema solicita ID de usuario
- El sistema valida que el usuario exista
- **El sistema valida que el usuario esté Activo (no Suspendido)**
- El sistema muestra información del usuario y sus préstamos actuales
- El sistema solicita ISBN del libro
- El sistema valida que el libro exista
- **El sistema valida que haya ejemplares disponibles (disponibles > 0)**
- **El sistema valida que el usuario NO haya excedido su límite de préstamos**
- El sistema genera ID de préstamo único (P-000001, P-000002, ...)
- El sistema calcula fecha de devolución prevista según tipo de usuario:
  - Estudiante: +15 días
  - Profesor: +30 días
  - Personal: +20 días
- El sistema decrementa "disponibles" del libro en 1
- El sistema registra:
  - ID préstamo, ID usuario, ISBN libro
  - Fecha de préstamo (hoy)
  - Fecha de devolución prevista (calculada)
  - Estado: "Activo"
- Muestra comprobante con toda la información
- Muestra "[OK] Préstamo registrado. ID: P-XXXXXX"

**Validaciones Críticas:**
1. Usuario debe existir y estar Activo
2. Libro debe existir y tener copias disponibles
3. Usuario no debe exceder límite de préstamos simultáneos
4. Si alguna validación falla, muestra error específico y no realiza préstamo

**Ejemplo de Rechazo:**
```
[ERROR] El usuario ha alcanzado su límite de préstamos (3/3 activos)
[INFO] Libros actuales: [Lista de libros prestados]
```

---

### HU-018: Devolver Libro Prestado

**Como** bibliotecario
**Quiero** registrar la devolución de un libro
**Para** actualizar disponibilidad y calcular multas si hay retraso

**Criterios de Aceptación:**
- El sistema solicita ID de préstamo
- El sistema valida que el préstamo exista
- **El sistema valida que el préstamo esté en estado "Activo"**
- El sistema muestra información del préstamo:
  - Usuario, libro, fecha de préstamo
  - Fecha de devolución prevista
  - Días transcurridos
- El sistema calcula días de retraso:
  - Si hoy <= fecha prevista: 0 días de retraso
  - Si hoy > fecha prevista: (hoy - fecha prevista) días
- Si hay retraso, el sistema calcula multa automáticamente:
  - Base: $500 por día de retraso
  - Máximo: $50,000
  - Descuento estudiante: 50% en primera multa
- El sistema:
  - Registra fecha de devolución real (hoy)
  - Cambia estado del préstamo a "Devuelto"
  - Registra días de retraso
  - Incrementa "disponibles" del libro en 1
  - Si hay retraso, crea registro de multa automáticamente
- El sistema verifica si hay reservas pendientes del libro
- Si hay reservas, muestra notificación con lista de usuarios en espera
- Muestra resumen de devolución:
  - Fecha de devolución
  - Días de retraso (si aplica)
  - Multa generada (si aplica)
  - Estado del libro devuelto
- Muestra "[OK] Devolución registrada exitosamente"

**Escenarios:**

1. **Devolución a tiempo:**
   - 0 días de retraso
   - No genera multa
   - Libro disponible inmediatamente

2. **Devolución con retraso (estudiante, primera multa):**
   - Calcula días de retraso
   - Genera multa con 50% descuento
   - Muestra "[ADVERTENCIA] Multa generada: $XXX (50% descuento aplicado)"

3. **Devolución con retraso (otros casos):**
   - Calcula días de retraso
   - Genera multa completa
   - Muestra "[ADVERTENCIA] Multa generada: $XXX"

4. **Libro con reservas pendientes:**
   - Procesa devolución normal
   - Muestra "[INFO] Hay X reservas pendientes para este libro"
   - Lista usuarios en espera por prioridad

---

### HU-019: Renovar Préstamo

**Como** bibliotecario
**Quiero** renovar un préstamo activo
**Para** extender el período de préstamo sin devolución física

**Criterios de Aceptación:**
- El sistema solicita ID de préstamo
- El sistema valida que el préstamo exista
- **El sistema valida que el préstamo esté en estado "Activo"**
- **El sistema valida que NO esté vencido**
- **El sistema valida que NO existan reservas del libro**
- El sistema muestra información del préstamo actual
- El sistema solicita días de extensión (número positivo)
- El sistema calcula nueva fecha de devolución prevista
- El sistema actualiza fecha de devolución prevista
- Muestra nueva fecha de devolución
- Muestra "[OK] Préstamo renovado hasta [nueva fecha]"

**Restricciones:**
- No se puede renovar préstamo vencido
- No se puede renovar si hay reservas pendientes del libro
- La renovación extiende desde la fecha prevista original, no desde hoy

**Ejemplo:**
```
Préstamo actual:
- Fecha devolución prevista: 2024-02-15
- Hoy: 2024-02-10

Renovar por: 10 días

Nueva fecha devolución: 2024-02-25
[OK] Préstamo renovado exitosamente
```

---

### HU-020: Listar Préstamos Activos

**Como** bibliotecario
**Quiero** ver todos los préstamos activos
**Para** conocer qué libros están prestados actualmente

**Criterios de Aceptación:**
- El sistema muestra todos los préstamos con estado "Activo"
- Para cada préstamo muestra:
  - ID de préstamo
  - Usuario (ID y nombre)
  - Libro (ISBN y título)
  - Fecha de préstamo
  - Fecha de devolución prevista
  - Días restantes o días de retraso
  - Estado visual (A tiempo / Vencido)
- Los préstamos se ordenan por fecha de devolución (más urgentes primero)
- Muestra contador total de préstamos activos
- Indica visualmente préstamos vencidos con marcador "[VENCIDO]"
- Si no hay préstamos activos, muestra "[INFO] No hay préstamos activos"

**Ejemplo de Salida:**
```
PRESTAMOS ACTIVOS (Total: 15)

1. [P-000001] [VENCIDO]
   Usuario: U001 - María García
   Libro: 9788420412146 - Cien Años de Soledad
   Préstamo: 2024-01-15 | Vencía: 2024-01-30
   Retraso: 5 días

2. [P-000002] [A TIEMPO]
   Usuario: U002 - Juan Pérez
   Libro: 9788437604947 - Don Quijote
   Préstamo: 2024-02-01 | Vence: 2024-02-16
   Restante: 3 días
```

---

### HU-021: Listar Préstamos de un Usuario

**Como** bibliotecario
**Quiero** ver los préstamos activos de un usuario específico
**Para** saber qué libros tiene prestados

**Criterios de Aceptación:**
- El sistema solicita ID de usuario
- El sistema valida que el usuario exista
- El sistema muestra información del usuario
- El sistema muestra préstamos activos del usuario
- Para cada préstamo muestra información detallada similar a HU-020
- Muestra contador de préstamos activos vs límite
- Muestra días promedio de préstamo
- Si no tiene préstamos activos, muestra "[INFO] El usuario no tiene préstamos activos"

---

### HU-022: Listar Préstamos Vencidos

**Como** bibliotecario
**Quiero** ver todos los préstamos vencidos
**Para** hacer seguimiento de devoluciones atrasadas

**Criterios de Aceptación:**
- El sistema muestra préstamos donde: estado = "Activo" Y hoy > fecha_devolucion_prevista
- Para cada préstamo muestra:
  - Información completa del préstamo
  - Días de retraso
  - Multa estimada acumulada
  - Información de contacto del usuario
- Ordena por días de retraso (mayor a menor)
- Muestra totales:
  - Cantidad de préstamos vencidos
  - Total de días de retraso acumulados
  - Total de multas estimadas
- Permite exportar listado para gestión
- Si no hay préstamos vencidos, muestra "[INFO] No hay préstamos vencidos"

---

## 4. Gestión de Multas

### HU-023: Generación Automática de Multas

**Como** sistema
**Quiero** generar multas automáticamente en devoluciones con retraso
**Para** penalizar el incumplimiento de fechas

**Criterios de Aceptación:**
- El sistema genera multa automáticamente al procesar devolución con retraso
- Cálculo de multa:
  - Base: $500 por día de retraso
  - Tope máximo: $50,000
  - Fórmula: MIN(dias_retraso * 500, 50000)
- Descuento para estudiantes en primera multa:
  - El sistema verifica si es la primera multa del estudiante
  - Si es primera multa Y tipo = "Estudiante": aplica 50% descuento
  - Fórmula con descuento: monto * 0.5
- El sistema genera ID único de multa (M-000001, M-000002, ...)
- El sistema registra:
  - ID multa, ID usuario, ID préstamo
  - Monto calculado
  - Motivo: "Retraso en devolución"
  - Días de retraso
  - Fecha de generación (hoy)
  - Estado: "Pendiente"
- El sistema actualiza el campo "multa" en el préstamo
- El sistema notifica al usuario la multa generada

**Ejemplos de Cálculo:**

1. **Estudiante, primera multa, 5 días de retraso:**
   - Base: 5 * $500 = $2,500
   - Descuento 50%: $2,500 * 0.5 = $1,250
   - Multa final: $1,250

2. **Profesor, 10 días de retraso:**
   - Base: 10 * $500 = $5,000
   - Sin descuento
   - Multa final: $5,000

3. **Estudiante, segunda multa, 3 días:**
   - Base: 3 * $500 = $1,500
   - Sin descuento (no es primera multa)
   - Multa final: $1,500

4. **Retraso extremo, 150 días:**
   - Base: 150 * $500 = $75,000
   - Tope máximo: $50,000
   - Multa final: $50,000

---

### HU-024: Consultar Multas de Usuario

**Como** bibliotecario
**Quiero** consultar las multas de un usuario
**Para** informarle sobre sus deudas pendientes

**Criterios de Aceptación:**
- El sistema solicita ID de usuario
- El sistema valida que el usuario exista
- El sistema muestra resumen del usuario
- El sistema muestra dos secciones:

  **Multas Pendientes:**
  - Lista de todas las multas no pagadas
  - Para cada multa: ID, préstamo relacionado, monto, días de retraso, fecha
  - Total acumulado de multas pendientes

  **Multas Pagadas:**
  - Historial de multas ya saldadas
  - Para cada multa: ID, monto, fecha de generación, fecha de pago
  - Total histórico pagado
- Muestra estadísticas:
  - Total de multas generadas
  - Total pagado
  - Total pendiente
  - Promedio de días de retraso
- Si no tiene multas, muestra "[INFO] El usuario no tiene multas registradas"

---

### HU-025: Registrar Pago de Multa

**Como** bibliotecario
**Quiero** registrar el pago de una multa
**Para** actualizar el estado de deuda del usuario

**Criterios de Aceptación:**
- El sistema solicita ID de multa
- El sistema valida que la multa exista
- **El sistema valida que la multa esté en estado "Pendiente"**
- El sistema muestra información de la multa:
  - Usuario afectado
  - Préstamo relacionado
  - Monto a pagar
  - Días de retraso
  - Fecha de generación
- El sistema solicita confirmación de pago
- Al confirmar:
  - Cambia estado a "Pagada"
  - Registra fecha de pago (hoy)
  - Mantiene el monto original (no se modifica)
- Muestra comprobante de pago
- Muestra "[OK] Pago registrado exitosamente"
- Si la multa ya está pagada, muestra "[ERROR] La multa ya fue pagada el [fecha]"

**Nota:** El sistema NO procesa pagos reales de dinero, solo registra que se efectuó el pago.

---

### HU-026: Listar Todas las Multas Pendientes

**Como** bibliotecario
**Quiero** ver todas las multas pendientes del sistema
**Para** hacer seguimiento de cobranzas

**Criterios de Aceptación:**
- El sistema muestra todas las multas con estado "Pendiente"
- Para cada multa muestra:
  - ID de multa
  - Usuario (ID y nombre)
  - Monto
  - Días de retraso
  - Fecha de generación
  - Días desde generación
  - Información de contacto del usuario
- Ordena por monto (mayor a menor)
- Muestra totales:
  - Cantidad de multas pendientes
  - Monto total a cobrar
  - Promedio de multa
- Permite filtrar por rango de montos
- Si no hay multas pendientes, muestra "[INFO] No hay multas pendientes"

---

### HU-027: Estadísticas de Multas

**Como** administrador
**Quiero** ver estadísticas generales de multas
**Para** analizar el comportamiento de cumplimiento

**Criterios de Aceptación:**
- El sistema muestra estadísticas generales:

  **Totales:**
  - Total de multas generadas (histórico)
  - Total de multas pendientes
  - Total de multas pagadas
  - Monto total generado
  - Monto total cobrado
  - Monto total pendiente

  **Promedios:**
  - Promedio de días de retraso
  - Promedio de monto por multa
  - Porcentaje de multas pagadas

  **Por Tipo de Usuario:**
  - Estudiantes: cantidad, monto total, promedio
  - Profesores: cantidad, monto total, promedio
  - Personal: cantidad, monto total, promedio

  **Top 5:**
  - Usuarios con más multas
  - Usuarios con mayor deuda acumulada

- Permite filtrar por período (último mes, últimos 3 meses, último año, todo)
- Muestra gráfico de tendencias (opcional)

---

## 5. Gestión de Reservas

### HU-028: Crear Reserva de Libro

**Como** bibliotecario
**Quiero** crear una reserva de libro para un usuario
**Para** asegurarle un ejemplar cuando esté disponible

**Criterios de Aceptación:**
- El sistema solicita ID de usuario
- El sistema valida que el usuario exista y esté Activo
- El sistema solicita ISBN del libro
- El sistema valida que el libro exista
- **El sistema verifica disponibilidad del libro:**
  - Si hay copias disponibles: muestra "[INFO] El libro está disponible. Realizar préstamo directo"
  - Si NO hay copias disponibles: procede con reserva
- **El sistema valida que el usuario NO tenga reserva activa del mismo libro**
- El sistema muestra información del libro y cola de espera actual
- El sistema genera ID único de reserva (R-000001, R-000002, ...)
- El sistema asigna prioridad automáticamente (último en cola)
- El sistema calcula fecha de vencimiento (+7 días desde hoy)
- El sistema registra:
  - ID reserva, ID usuario, ISBN libro
  - Fecha de reserva (hoy)
  - Fecha de vencimiento (hoy + 7 días)
  - Estado: "Activa"
  - Prioridad (posición en cola)
- Muestra información de la reserva creada
- Muestra posición en cola de espera
- Muestra "[OK] Reserva creada. Prioridad: X"

**Validaciones:**
- Solo se permite reservar libros sin ejemplares disponibles
- Un usuario no puede tener múltiples reservas del mismo libro
- Usuario debe estar Activo

**Ejemplo:**
```
Libro: Cien Años de Soledad
Disponibles: 0 de 5
Reservas actuales: 2

Creando reserva para: U003 - Carlos Ruiz
Prioridad asignada: 3
Válida hasta: 2024-02-15

[OK] Reserva creada exitosamente
[INFO] Será notificado cuando el libro esté disponible
```

---

### HU-029: Notificar Disponibilidad de Libro Reservado

**Como** sistema
**Quiero** notificar automáticamente cuando un libro reservado esté disponible
**Para** que el usuario con mayor prioridad pueda retirarlo

**Criterios de Aceptación:**
- El sistema se activa cuando se devuelve un libro
- El sistema verifica si existen reservas activas del libro
- Si existen reservas:
  - Identifica la reserva con prioridad 1 (primera en cola)
  - Muestra notificación destacada:
    ```
    [NOTIFICACION] Libro disponible para reserva
    Usuario: [ID] - [Nombre]
    Contacto: [Email] / [Teléfono]
    Libro: [Título]
    Prioridad: 1 de X
    Reserva vence: [Fecha]
    ```
  - El bibliotecario debe contactar al usuario
  - Muestra opciones:
    1. Cumplir reserva (realizar préstamo)
    2. Cancelar reserva (usuario no disponible)
    3. Volver después
- La reserva permanece activa hasta que se cumpla o venza

---

### HU-030: Cumplir Reserva

**Como** bibliotecario
**Quiero** cumplir una reserva cuando el usuario retira el libro
**Para** convertir la reserva en préstamo

**Criterios de Aceptación:**
- El sistema solicita ID de reserva
- El sistema valida que la reserva exista
- **El sistema valida que el estado sea "Activa"**
- **El sistema valida que NO esté vencida**
- **El sistema valida que el libro tenga ejemplares disponibles**
- El sistema muestra información de la reserva
- El sistema solicita confirmación
- Al confirmar:
  - Cambia estado de reserva a "Cumplida"
  - Realiza préstamo automático (HU-017)
  - Decrementa disponibles del libro
  - Actualiza prioridades de reservas restantes
- Muestra comprobante de préstamo
- Muestra "[OK] Reserva cumplida. Préstamo creado: P-XXXXXX"

**Flujo Automático:**
1. Reserva → Cumplida
2. Crea préstamo nuevo
3. Reduce disponibles
4. Reorganiza cola de reservas

---

### HU-031: Cancelar Reserva

**Como** bibliotecario
**Quiero** cancelar una reserva
**Para** eliminarla cuando el usuario ya no la necesita

**Criterios de Aceptación:**
- El sistema solicita ID de reserva
- El sistema valida que la reserva exista
- **El sistema valida que el estado sea "Activa"**
- El sistema muestra información de la reserva
- El sistema solicita motivo de cancelación (opcional)
- El sistema solicita confirmación
- Al confirmar:
  - Cambia estado a "Cancelada"
  - Reorganiza prioridades de reservas restantes del mismo libro
  - Libera posición en cola
- Si había otras reservas del libro, notifica al siguiente en prioridad
- Muestra "[OK] Reserva cancelada exitosamente"

**Motivos Comunes:**
- Usuario ya no necesita el libro
- Usuario no respondió notificación
- Usuario solicitó cancelación
- Duplicado

---

### HU-032: Vencer Reservas Expiradas

**Como** sistema
**Quiero** vencer automáticamente reservas con más de 7 días
**Para** mantener la cola de espera actualizada

**Criterios de Aceptación:**
- El sistema revisa periódicamente las reservas activas
- Para cada reserva donde: estado = "Activa" Y hoy > fecha_vencimiento
- El sistema automáticamente:
  - Cambia estado a "Vencida"
  - Reorganiza prioridades de reservas restantes
  - Registra fecha de vencimiento
- El proceso puede ejecutarse:
  - Al iniciar el sistema
  - Al consultar reservas
  - Mediante opción manual del menú
- Muestra reporte de reservas vencidas en la sesión
- Las reservas vencidas NO se eliminan, solo cambian de estado

**Configuración:**
- Período de vencimiento: 7 días (constante configurable)
- Ejecución automática en operaciones de reserva

---

### HU-033: Consultar Cola de Espera de un Libro

**Como** bibliotecario
**Quiero** ver la cola de reservas de un libro específico
**Para** conocer la demanda y orden de prioridad

**Criterios de Aceptación:**
- El sistema solicita ISBN del libro
- El sistema valida que el libro exista
- El sistema muestra información del libro:
  - Título, autor
  - Total de ejemplares
  - Disponibles actuales
  - Préstamos activos
- El sistema muestra reservas ordenadas por prioridad (1, 2, 3, ...)
- Para cada reserva muestra:
  - Prioridad
  - Usuario (ID y nombre)
  - Fecha de reserva
  - Fecha de vencimiento
  - Días restantes hasta vencimiento
  - Estado
  - Contacto
- Muestra totales:
  - Total de reservas activas
  - Tiempo estimado de espera (basado en período promedio de préstamo)
- Si no hay reservas, muestra "[INFO] No hay reservas para este libro"

**Ejemplo:**
```
Libro: Cien Años de Soledad
Disponibles: 0 de 5
Préstamos activos: 5

COLA DE RESERVAS (Total: 3)

1. Prioridad 1 [ACTIVA]
   Usuario: U005 - Ana Torres
   Reserva: 2024-02-01 | Vence: 2024-02-08
   Días restantes: 3
   Contacto: ana.torres@ejemplo.com

2. Prioridad 2 [ACTIVA]
   Usuario: U008 - Luis Gómez
   Reserva: 2024-02-03 | Vence: 2024-02-10
   Días restantes: 5

3. Prioridad 3 [ACTIVA]
   Usuario: U012 - Carmen Díaz
   Reserva: 2024-02-04 | Vence: 2024-02-11
   Días restantes: 6

Tiempo estimado espera para última posición: ~45 días
```

---

### HU-034: Listar Reservas de Usuario

**Como** bibliotecario
**Quiero** ver las reservas de un usuario específico
**Para** conocer qué libros tiene en cola de espera

**Criterios de Aceptación:**
- El sistema solicita ID de usuario
- El sistema valida que el usuario exista
- El sistema muestra información del usuario
- El sistema muestra reservas del usuario agrupadas por estado:

  **Reservas Activas:**
  - Libro, prioridad en cola, fecha de vencimiento

  **Reservas Cumplidas:**
  - Libro, fecha de cumplimiento, préstamo generado

  **Reservas Canceladas/Vencidas:**
  - Libro, motivo, fecha de cancelación/vencimiento

- Para cada reserva activa muestra:
  - ID de reserva
  - Libro (ISBN y título)
  - Prioridad actual en la cola
  - Fecha de reserva
  - Fecha de vencimiento
  - Días restantes
  - Posición estimada de espera
- Muestra contador de reservas activas
- Si no tiene reservas, muestra "[INFO] El usuario no tiene reservas"

---

## 6. Reportes y Estadísticas

### HU-035: Reporte de Libros Más Prestados

**Como** administrador
**Quiero** ver los libros más prestados
**Para** identificar los títulos más populares

**Criterios de Aceptación:**
- El sistema solicita cantidad de resultados (top N)
- El sistema cuenta préstamos totales por libro (activos + históricos)
- El sistema ordena libros por cantidad de préstamos (mayor a menor)
- El sistema muestra los top N libros
- Para cada libro muestra:
  - Posición en el ranking
  - ISBN y título
  - Autor
  - Categoría
  - Total de préstamos
  - Disponibilidad actual
  - Porcentaje sobre total de préstamos
- Muestra totales:
  - Total de préstamos en el sistema
  - Porcentaje acumulado del top N
- Permite filtrar por:
  - Categoría
  - Período de tiempo
  - Tipo de usuario
- Permite exportar resultados

**Ejemplo:**
```
[REPORTE] TOP 5 LIBROS MAS PRESTADOS

1. [9788420412146] Cien Años de Soledad
   Autor: Gabriel García Márquez
   Categoría: Ficción
   Préstamos: 45 (18.5% del total)
   Disponibilidad: 2/5

2. [9788437604947] Don Quijote
   Autor: Miguel de Cervantes
   Categoría: Ficción
   Préstamos: 38 (15.6% del total)
   Disponibilidad: 1/3

...

Total préstamos sistema: 243
Top 5 representa: 72.4% del total
```

---

### HU-036: Reporte de Usuarios Más Activos

**Como** administrador
**Quiero** ver los usuarios más activos
**Para** reconocer a los lectores frecuentes

**Criterios de Aceptación:**
- El sistema solicita cantidad de resultados (top N)
- El sistema cuenta préstamos totales por usuario
- El sistema ordena usuarios por cantidad de préstamos (mayor a menor)
- El sistema muestra los top N usuarios
- Para cada usuario muestra:
  - Posición en el ranking
  - ID y nombre
  - Tipo de usuario
  - Total de préstamos
  - Préstamos activos actuales
  - Promedio de días de préstamo
  - Multas acumuladas (si las tiene)
  - Tasa de devolución a tiempo
  - Categorías preferidas
- Muestra estadísticas:
  - Promedio general de préstamos
  - Usuario más activo vs promedio
- Permite filtrar por tipo de usuario
- Permite exportar resultados

---

### HU-037: Reporte de Libros Nunca Prestados

**Como** administrador
**Quiero** ver libros que nunca se han prestado
**Para** revisar el inventario y considerar removerlos

**Criterios de Aceptación:**
- El sistema identifica libros sin ningún préstamo histórico
- El sistema lista todos estos libros
- Para cada libro muestra:
  - ISBN y título
  - Autor y editorial
  - Año de publicación
  - Categoría
  - Cantidad de ejemplares
  - Fecha de ingreso al catálogo (si está registrada)
  - Días desde ingreso
- Agrupa por categoría
- Muestra totales:
  - Cantidad de libros sin préstamos
  - Porcentaje sobre catálogo total
  - Total de ejemplares sin uso
- Permite ordenar por:
  - Antigüedad
  - Cantidad de ejemplares
  - Categoría
- Sugiere acciones (marcar para revisión, donar, etc.)

---

### HU-038: Reporte de Préstamos Vencidos con Detalle

**Como** administrador
**Quiero** ver reporte detallado de préstamos vencidos
**Para** gestionar recuperación y multas

**Criterios de Aceptación:**
- El sistema muestra todos los préstamos vencidos (activos con retraso)
- Para cada préstamo muestra:
  - ID de préstamo
  - Usuario (ID, nombre, tipo, contacto)
  - Libro (ISBN, título)
  - Fecha de préstamo
  - Fecha que debió devolverse
  - Días de retraso
  - Multa estimada acumulada
  - Intentos de contacto previos (si se registran)
- Agrupa por rangos de retraso:
  - 1-7 días (leve)
  - 8-15 días (moderado)
  - 16-30 días (grave)
  - Más de 30 días (crítico)
- Muestra totales por rango
- Muestra totales generales:
  - Total préstamos vencidos
  - Total días de retraso acumulados
  - Total multas estimadas
  - Valor de libros en riesgo
- Permite exportar con información de contacto
- Marca prioridades de seguimiento

---

### HU-039: Estadísticas de Ocupación de la Biblioteca

**Como** administrador
**Quiero** ver el porcentaje de ocupación de la biblioteca
**Para** conocer qué tan utilizado está el inventario

**Criterios de Aceptación:**
- El sistema calcula:

  **Ocupación por Ejemplares:**
  - Total de ejemplares en catálogo
  - Total de ejemplares prestados
  - Porcentaje de ocupación

  **Ocupación por Títulos:**
  - Total de títulos en catálogo
  - Títulos con al menos un ejemplar prestado
  - Porcentaje de títulos activos

  **Disponibilidad:**
  - Ejemplares disponibles
  - Ejemplares en préstamo
  - Ejemplares reservados (no disponibles pero en biblioteca)

- Muestra gráficos de distribución:
  - Por categoría
  - Por tipo de usuario
  - Tendencia histórica

- Muestra comparativas:
  - Mes actual vs mes anterior
  - Tendencia de los últimos 6 meses

- Identifica:
  - Categorías más/menos utilizadas
  - Días de mayor/menor actividad
  - Horas pico (si se registra)

**Ejemplo:**
```
[REPORTE] OCUPACION DE LA BIBLIOTECA

EJEMPLARES:
Total en catálogo: 500
En préstamo: 245
Disponibles: 255
Ocupación: 49%

TITULOS:
Total: 150
Con préstamos activos: 87
Sin actividad: 63
Tasa de uso: 58%

POR CATEGORIA:
- Ficción: 65% ocupación (89/137)
- Académico: 42% ocupación (54/129)
- Infantil: 38% ocupación (31/82)
...

TENDENCIA:
Mes actual: 49%
Mes anterior: 52%
Variación: -3%
```

---

### HU-040: Reporte de Estadísticas de Multas por Período

**Como** administrador
**Quiero** ver estadísticas de multas en un período
**Para** analizar cumplimiento y recaudación

**Criterios de Aceptación:**
- El sistema solicita período:
  - Último mes
  - Últimos 3 meses
  - Último año
  - Todo el historial
  - Rango personalizado
- El sistema muestra para el período:

  **Generación de Multas:**
  - Cantidad de multas generadas
  - Monto total generado
  - Promedio por multa
  - Días promedio de retraso

  **Cobro:**
  - Cantidad de multas pagadas
  - Monto total cobrado
  - Tasa de recuperación
  - Tiempo promedio hasta pago

  **Pendientes:**
  - Cantidad de multas pendientes
  - Monto total pendiente
  - Antigüedad promedio

  **Por Tipo de Usuario:**
  - Estudiantes: cantidad, monto, tasa pago
  - Profesores: cantidad, monto, tasa pago
  - Personal: cantidad, monto, tasa pago

  **Top 5:**
  - Usuarios con más multas
  - Usuarios con mayor deuda

- Muestra gráficos de tendencia
- Permite comparar períodos
- Permite exportar datos

---

## 7. Administración del Sistema

### HU-041: Guardar Datos Manualmente

**Como** bibliotecario
**Quiero** guardar manualmente todos los datos
**Para** asegurar que los cambios se persistan

**Criterios de Aceptación:**
- El sistema muestra opción en menú principal
- Al seleccionar, el sistema guarda todos los archivos:
  - catalogo_libros.json
  - usuarios.json
  - prestamos.json
  - reservas.json
  - multas.json
- El sistema muestra progreso de guardado
- El sistema valida que cada archivo se guardó correctamente
- El sistema muestra resumen:
  - Archivos guardados exitosamente
  - Cantidad de registros por archivo
  - Fecha y hora del guardado
- Si hay error en algún archivo, muestra advertencia específica
- Muestra "[OK] Todos los datos guardados exitosamente"

**Nota:** El sistema también guarda automáticamente al salir.

---

### HU-042: Crear Backup del Sistema

**Como** administrador
**Quiero** crear una copia de seguridad de todos los datos
**Para** prevenir pérdida de información

**Criterios de Aceptación:**
- El sistema muestra opción en menú principal
- Al seleccionar, el sistema:
  - Crea carpeta con timestamp: `backup_YYYYMMDD_HHMMSS/`
  - Copia todos los archivos JSON a la carpeta de backup
  - Valida integridad de cada copia
- El sistema muestra progreso del backup
- El sistema muestra resumen:
  - Ubicación del backup
  - Archivos incluidos
  - Tamaño total
  - Fecha y hora
- El backup incluye:
  - catalogo_libros.csv
  - usuarios.csv
  - prestamos.csv
  - reservas.csv
  - multas.csv
- Muestra "[OK] Backup creado exitosamente en: [ruta]"
- Si hay error, mantiene archivos originales intactos

**Ubicación del Backup:**
```
Nofunciona-main/
├── data/
│   ├── catalogo_libros.csv
│   └── ...
├── backup_20250215_143022/
│   ├── catalogo_libros.csv
│   └── ...
└── main.py
```

---

### HU-043: Restaurar Datos desde Backup

**Como** administrador
**Quiero** restaurar datos desde un backup
**Para** recuperar información en caso de error

**Criterios de Aceptación:**
- El sistema lista backups disponibles con fecha/hora
- El usuario selecciona backup a restaurar
- **El sistema solicita confirmación con advertencia:**
  ```
  [ADVERTENCIA] Esta acción sobrescribirá los datos actuales
  ¿Está seguro de continuar? (escriba CONFIRMAR)
  ```
- Al confirmar, el sistema:
  - Crea backup de seguridad de datos actuales primero
  - Copia archivos desde backup seleccionado a carpeta data/
  - Valida integridad de archivos restaurados
  - Recarga datos en memoria
- El sistema muestra progreso de restauración
- El sistema valida que todos los archivos se restauraron correctamente
- Muestra resumen de datos restaurados
- Muestra "[OK] Datos restaurados exitosamente desde backup [fecha]"
- Si hay error, mantiene datos actuales sin cambios

**Seguridad:**
- Siempre crear backup de datos actuales antes de restaurar
- Validar integridad de archivos restaurados
- Permitir cancelar operación

---

### HU-044: Ver Información del Sistema

**Como** administrador
**Quiero** ver información general del sistema
**Para** conocer el estado actual y estadísticas generales

**Criterios de Aceptación:**
- El sistema muestra resumen general:

  **Información del Sistema:**
  - Versión del sistema
  - Fecha de última actualización
  - Python versión requerida (3.10+)

  **Estadísticas de Datos:**
  - Total de libros en catálogo
  - Total de ejemplares
  - Total de usuarios registrados
  - Préstamos activos
  - Multas pendientes
  - Reservas activas

  **Estadísticas de Uso:**
  - Total de préstamos históricos
  - Promedio de préstamos diarios
  - Tasa de devolución a tiempo
  - Total de multas generadas
  - Total cobrado

  **Estado de Archivos:**
  - Tamaño de cada archivo CSV
  - Fecha de última modificación
  - Cantidad de registros por archivo
  - Integridad de datos

  **Espacio en Disco:**
  - Espacio usado por datos
  - Espacio usado por backups
  - Espacio total disponible

**Ejemplo:**
```
[INFO] INFORMACION DEL SISTEMA

Version: 1.0
Python: 3.10+
Ultima actualizacion: 2024-02-15

CATALOGO:
- Libros: 150 títulos
- Ejemplares: 500 unidades
- Disponibles: 255 (51%)

USUARIOS:
- Registrados: 85
- Activos: 78
- Suspendidos: 7

ACTIVIDAD:
- Préstamos activos: 245
- Préstamos históricos: 1,247
- Promedio diario: 8.3 préstamos
- Tasa devolución a tiempo: 87%

MULTAS:
- Total generado: $125,000
- Cobrado: $98,500
- Pendiente: $26,500

ARCHIVOS:
- catalogo_libros.csv: 45 KB (150 registros)
- usuarios.csv: 28 KB (85 registros)
- prestamos.csv: 156 KB (1,247 registros)
- multas.csv: 42 KB (187 registros)
- reservas.csv: 12 KB (23 registros)

BACKUPS: 5 copias (Total: 1.2 MB)
```

---

### HU-045: Salir del Sistema

**Como** usuario
**Quiero** salir del sistema de forma segura
**Para** cerrar la aplicación guardando todos los cambios

**Criterios de Aceptación:**
- El sistema muestra opción "Salir" en menú principal
- Al seleccionar, el sistema:
  - Guarda automáticamente todos los datos
  - Muestra progreso de guardado
  - Confirma que todos los archivos se guardaron
- El sistema muestra mensaje de despedida
- El sistema finaliza la ejecución limpiamente
- Si hay error al guardar, muestra advertencia y pregunta si desea salir de todas formas
- Muestra estadísticas de la sesión (opcional):
  - Duración de la sesión
  - Operaciones realizadas
  - Registros modificados

**Mensaje de Salida:**
```
Guardando datos...
[OK] catalogo_libros.csv guardado
[OK] usuarios.csv guardado
[OK] prestamos.csv guardado
[OK] reservas.csv guardado
[OK] multas.csv guardado

Todos los datos guardados exitosamente.

Gracias por usar el Sistema de Gestion de Biblioteca Escolar
Hasta pronto!
```

**Guardado en Interrupción:**
- Si el usuario presiona Ctrl+C, el sistema captura la señal
- Guarda datos automáticamente antes de salir
- Muestra mensaje de guardado de emergencia
- Finaliza limpiamente

---

## Resumen de Historias de Usuario

**Total: 45 Historias de Usuario**

- **Gestión de Catálogo:** 9 historias (HU-001 a HU-009)
- **Gestión de Usuarios:** 7 historias (HU-010 a HU-016)
- **Gestión de Préstamos:** 6 historias (HU-017 a HU-022)
- **Gestión de Multas:** 5 historias (HU-023 a HU-027)
- **Gestión de Reservas:** 7 historias (HU-028 a HU-034)
- **Reportes y Estadísticas:** 6 historias (HU-035 a HU-040)
- **Administración del Sistema:** 5 historias (HU-041 a HU-045)

---

## Priorización (MoSCoW)

### Must Have (Críticas)
- HU-001, HU-002, HU-004: Gestión básica de catálogo
- HU-010, HU-011: Gestión básica de usuarios
- HU-017, HU-018: Realizar y devolver préstamos
- HU-023: Generación automática de multas
- HU-041, HU-045: Guardado y salida del sistema

### Should Have (Importantes)
- HU-003, HU-005, HU-006: Búsquedas y filtros avanzados
- HU-012, HU-013, HU-014, HU-015: Gestión completa de usuarios
- HU-019, HU-020, HU-021, HU-022: Gestión completa de préstamos
- HU-024, HU-025, HU-026: Gestión de multas
- HU-028, HU-029, HU-030, HU-031: Sistema de reservas

### Could Have (Deseables)
- HU-007, HU-008, HU-009: Actualización avanzada de catálogo
- HU-016: Historial de usuario
- HU-027: Estadísticas de multas
- HU-032, HU-033, HU-034: Gestión avanzada de reservas
- HU-035, HU-036, HU-037, HU-038, HU-039, HU-040: Reportes
- HU-042, HU-043: Sistema de backup

### Won't Have (Futuras)
- HU-044: Información del sistema (informativa, no crítica)

---

## Notas de Implementación

### Validaciones Críticas
- **No usar expresiones regulares** - Todas las validaciones con métodos de string
- **No usar enumerate()** - Usar contadores manuales
- **No usar emojis** - Usar ASCII ([OK], [ERROR], [INFO])
- **Encoding UTF-8** - Todos los archivos JSON
- **Python 3.10+** - Requerido para match/case

### Mensajes de Usuario
- Todos los mensajes en español
- Formato consistente: [TIPO] Mensaje
- Tipos: OK, ERROR, INFO, ADVERTENCIA, REPORTE, NOTIFICACION

### Persistencia
- Guardado automático al salir
- Validación de integridad al cargar
- Backup manual disponible
- 5 archivos CSV separados (UTF-8)

---

**Versión:** 1.0
**Fecha:** 2025
**Estado:** Completo
**Formato de Datos:** CSV (UTF-8)