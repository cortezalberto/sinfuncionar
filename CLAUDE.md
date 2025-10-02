# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a comprehensive school library management system implemented in **Python 3.10+** using a **pure functional programming paradigm** (no custom classes). The system manages books, users, loans, fines, and reservations with complete persistence in **CSV format**, automatic ID generation, validation, and reporting capabilities.

## Commands

### Running the Application
```bash
python main.py
```

### Development Commands
```bash
# Syntax checking
python -m py_compile main.py

# Test import (validates all syntax)
python -c "import main"

# Check Python version (requires 3.10+)
python --version

# Reset all data (for testing) - Windows
del /Q data\*.csv

# Reset all data (for testing) - Linux/Mac
rm -f data/*.csv

# Create data directory if missing - Windows
if not exist data mkdir data

# Create data directory if missing - Linux/Mac
mkdir -p data

# View specific data file contents - Windows
type data\catalogo_libros.csv
type data\usuarios.csv

# View specific data file contents - Linux/Mac
cat data/catalogo_libros.csv
cat data/usuarios.csv
```

## Architecture

### Code Structure (~2,040 lines)
The application follows a **pure functional programming approach** with complete separation of concerns:

- **Constants & Configuration** (lines 27-62): Business rules, file paths, user types, categories
- **Validation Layer** (lines 64-136): All input validation without regex - uses string methods only
- **Utilities** (lines 137-165): Date calculations, search helpers
- **Data Persistence** (lines 166-400+): CSV read/write functions with UTF-8 encoding
- **Business Logic** (lines 400-1200+): Core operations for catalog, users, loans, fines, reservations
- **Reporting** (lines 1200-1500+): Statistics and analytics functions
- **UI Layer** (lines 1500-2000+): Interactive menus using Python 3.10+ match/case
- **Main Entry Point** (final lines): Initialization and main menu loop

### Key Architectural Patterns

**No Custom Classes**: Entire system uses only native Python data structures (Dict, List) and functions. No OOP, no custom exceptions, no enumerations.

**String-Based Validation**: All validations implemented with string methods (`.isdigit()`, `.count()`, `.split()`) - **no regex**.

**Manual Iteration**: All loops use manual counters (`i = 1`, `i += 1`) - **no enumerate()**.

**ASCII-Only Output**: All console messages use ASCII characters `[OK]`, `[ERROR]`, `[INFO]` instead of emojis for Windows cp1252 compatibility.

**Automatic ID Generation**: Sequential IDs for users (U001), loans (P-000001), fines (M-000001), reservations (R-000001).

**Multi-File Persistence**: 5 separate CSV files for data isolation and better organization:
- `catalogo_libros.csv` - Books with ISBN as identifier
- `usuarios.csv` - Users with ID as identifier
- `prestamos.csv` - Loan records
- `reservas.csv` - Reservation records
- `multas.csv` - Fine records

**Error Handling Strategy**: No custom exceptions - functions return `None` on failure and print error messages directly. Main loop catches `KeyboardInterrupt` for clean shutdown.

**CSV Format**: All CSV files use UTF-8 encoding with headers. Dict-based entities (books, users) are stored as rows and loaded into dictionaries. List-based entities (loans, fines, reservations) are loaded as lists of dictionaries.

### Data Models

**Book** (stored in Dict by ISBN):
```python
{
    "isbn": "9780140449136",           # 13 digits (validated)
    "titulo": "La Odisea",
    "autor": "Homero",
    "editorial": "Penguin Classics",
    "año": 1996,                       # 1450-current year
    "categoria": "Ficción",            # See CATEGORIAS_VALIDAS
    "total_ejemplares": 5,
    "disponibles": 3,
    "ubicacion": "Estante A-12"
}
```

**User** (stored in Dict by ID):
```python
{
    "id_usuario": "U001",              # Auto-generated
    "nombre": "Juan Pérez",
    "tipo": "Estudiante",              # Estudiante, Profesor, Personal
    "email": "juan@example.com",       # Validated without regex
    "telefono": "555-1234",            # 7-15 digits validated
    "estado": "Activo",                # Activo, Suspendido
    "limite_prestamos": 3,             # Based on type
    "fecha_registro": "2024-01-15"
}
```

**Loan** (stored in List):
```python
{
    "id_prestamo": "P-000001",
    "id_usuario": "U001",
    "isbn_libro": "9780140449136",
    "fecha_prestamo": "2024-01-15",
    "fecha_devolucion_prevista": "2024-01-30",  # Auto-calculated by user type
    "fecha_devolucion_real": None,              # None if active
    "estado": "Activo",                         # Activo, Devuelto, Vencido
    "multa": 0.0,
    "dias_retraso": 0
}
```

**Fine** (stored in List):
```python
{
    "id_multa": "M-000001",
    "id_usuario": "U001",
    "id_prestamo": "P-000001",
    "monto": 1500.0,                   # $500/day, max $50,000
    "motivo": "Retraso en devolución",
    "dias_retraso": 3,
    "fecha_generacion": "2024-02-02",
    "estado": "Pendiente",             # Pendiente, Pagada
    "fecha_pago": None
}
```

**Reservation** (stored in List):
```python
{
    "id_reserva": "R-000001",
    "id_usuario": "U001",
    "isbn_libro": "9780140449136",
    "fecha_reserva": "2024-01-15",
    "fecha_vencimiento": "2024-01-22", # +7 days
    "estado": "Activa",                # Activa, Cumplida, Cancelada, Vencida
    "prioridad": 1
}
```

### Business Configuration (Configurable Constants)

**Loan Periods by User Type** (lines 37-41):
```python
PERIODOS_PRESTAMO = {
    "Estudiante": 15,   # days
    "Profesor": 30,
    "Personal": 20
}
```

**Loan Limits by User Type** (lines 43-47):
```python
LIMITES_PRESTAMO = {
    "Estudiante": 3,    # simultaneous loans
    "Profesor": 5,
    "Personal": 2
}
```

**Fine System** (lines 49-51):
```python
MULTA_POR_DIA = 500          # $500 per day late
MULTA_MAXIMA = 50000         # Maximum fine cap
DESCUENTO_ESTUDIANTE = 0.5   # 50% discount for students on first fine
```

**Valid Categories** (line 53):
```python
CATEGORIAS_VALIDAS = ["Ficción", "No Ficción", "Académico", "Referencia", "Infantil"]
```

## Business Rules

### Critical Validations

**ISBN Validation** (line 67): 13 digits, allows hyphens but validates numeric only
**Email Validation** (line 72): Exactly 1 `@`, local part ≤64 chars, domain has `.` with extension ≥2 chars - **no regex**
**Phone Validation** (line 103): 7-15 digits total, allows hyphens/spaces but counts only digits
**Year Validation** (line 123): Between 1450 and current year
**Date Validation** (line 113): Format YYYY-MM-DD, valid calendar date

### Loan Rules (lines 470-648)

**Before Creating Loan**:
- User must exist and be Active (not Suspended)
- Book must exist with available copies > 0
- User must not exceed their loan limit (based on user type)
- Auto-calculates return date based on user type

**Upon Return**:
- Calculates days late if past due date
- Automatically generates fine if late ($500/day)
- Applies 50% student discount on first fine
- Updates book availability
- Notifies if reservations exist for returned book

**Loan Renewal** (line 577):
- Only active loans can be renewed
- Extends return date by specified days

### Fine Rules (lines 649-737)

**Auto-Generation**:
- Created automatically upon late return
- $500 per day late, capped at $50,000
- Students get 50% discount on first fine
- Unique ID auto-generated (M-000001, M-000002...)

**Payment**:
- Marks fine as "Pagada" with payment date
- Does not reduce amount, only tracks payment status

### Reservation Rules (lines 738-918)

**Creation**:
- Only when book has 0 available copies
- Auto-expires after 7 days
- Priority assigned based on reservation order

**Fulfillment**:
- When book becomes available, system notifies
- First priority reservation gets notification
- Reservation marked as "Cumplida" when book loaned

**Expiration** (line 855):
- Reservations older than 7 days auto-expire
- Status changed to "Vencida"

## Important Implementation Details

**Windows Compatibility**: All output uses ASCII `[OK]`, `[ERROR]`, `[INFO]` instead of emojis to avoid Unicode errors on Windows cp1252. NEVER add emojis to output strings.

**UTF-8 Encoding**: All CSV files saved with UTF-8 to support Spanish characters (á, é, í, ó, ú, ñ). File operations must use `encoding='utf-8'` and `newline=''` for proper CSV handling.

**No Regex**: Email/phone/ISBN validation implemented with string methods only (`.isdigit()`, `.count()`, `.split()`) - NEVER use `re` module.

**No Enumerate**: All loops use manual counters (`i = 1; i += 1`) instead of `enumerate()` - NEVER use `enumerate()` function.

**No Custom Exceptions**: Error handling uses `return None` and direct `print()` statements - NEVER create custom exception classes.

**Single-File Architecture**: Entire ~2,040-line system in `main.py` - no modules or packages. All code must remain in single file.

**Auto-Save on Exit**: Data saved automatically when user selects "Exit" or presses Ctrl+C via signal handlers.

**Backup System**: Menu option 7 creates timestamped backup of all CSV files in `backup_YYYYMMDD_HHMMSS/` directory.

## Project Files

- `main.py`: Complete system (~2,040 lines) - single file containing entire application
- `data/` directory: Auto-created on first run
  - `catalogo_libros.csv` - Book catalog (CSV with headers)
  - `usuarios.csv` - Users (CSV with headers)
  - `prestamos.csv` - Loans (CSV with headers)
  - `reservas.csv` - Reservations (CSV with headers)
  - `multas.csv` - Fines (CSV with headers)
- `README.md`: Complete user documentation (680+ lines, Spanish)
- `HISTORIAS_USUARIO.md`: User stories (1,600+ lines, Spanish)
- `CLAUDE.md`: This file - development guidance
- `rubrica.md`: Evaluation rubric (Spanish)
- `enunciado.md`: Project assignment and requirements (Spanish)
- `ai_declaration.md`: **MANDATORY** - AI usage declaration (if AI tools were used)
- `metacognition.md`: **MANDATORY** - Metacognitive reflection on learning process

## Critical Constraints (DO NOT VIOLATE)

1. **NO regular expressions** - Use only string methods (`.isdigit()`, `.count()`, `.split()`, etc.)
2. **NO enumerate()** - Use manual counters: `i = 1` before loop, `i += 1` inside loop
3. **NO custom classes** - Only functions and native Dict/List structures
4. **NO custom exceptions** - Return `None` on errors, use `print()` for messages
5. **NO emojis in output** - Use ASCII only: `[OK]`, `[ERROR]`, `[INFO]`, `[ADVERTENCIA]`
6. **Single file only** - All code must remain in `main.py`, no imports of custom modules
7. **UTF-8 encoding** - All CSV file operations: `open(file, encoding='utf-8', newline='')`
8. **Python 3.10+ required** - Code uses `match/case` statements
9. **CSV format** - Use `csv.DictReader` and `csv.DictWriter` for all data persistence

## Making Changes

When modifying this codebase:

1. **Never add regex** - Reimplement with string methods if pattern matching needed
2. **Never add enumerate** - Convert any `for i, item in enumerate(list)` to manual counter
3. **Never add emojis** - Replace any Unicode symbols with ASCII equivalents in brackets
4. **Test on Windows** - Ensure no `UnicodeEncodeError` occurs (test output encoding)
5. **Preserve line structure** - Code is organized by line ranges (see Architecture section)
6. **Match/case only** - Menu systems must use `match/case`, not `if/elif` chains
7. **Spanish messages** - All user-facing text in Spanish, including error messages