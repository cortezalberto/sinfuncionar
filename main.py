#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Gestión de Biblioteca Escolar - Versión Completa
------------------------------------------------------------
Implementación funcional (sin clases POO) con:
- Gestión completa de catálogo de libros (ISBN, autor, editorial, etc.)
- Gestión de usuarios (estudiantes, profesores, personal)
- Sistema de préstamos con fechas y validaciones
- Sistema de multas automático
- Sistema de reservas con cola de espera
- Reportes y estadísticas
- Persistencia en 5 archivos CSV

Requisitos:
- Python 3.10+ (para match/case)
- Sin dependencias externas (solo biblioteca estándar)
"""

from __future__ import annotations

import csv
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional

# ============================================
# CONSTANTES Y CONFIGURACIÓN
# ============================================
RUTA_DATOS = Path("data")
ARCHIVO_CATALOGO = RUTA_DATOS / "catalogo_libros.csv"
ARCHIVO_USUARIOS = RUTA_DATOS / "usuarios.csv"
ARCHIVO_PRESTAMOS = RUTA_DATOS / "prestamos.csv"
ARCHIVO_RESERVAS = RUTA_DATOS / "reservas.csv"
ARCHIVO_MULTAS = RUTA_DATOS / "multas.csv"

PERIODOS_PRESTAMO = {
    "Estudiante": 15,
    "Profesor": 30,
    "Personal": 20
}

LIMITES_PRESTAMO = {
    "Estudiante": 3,
    "Profesor": 5,
    "Personal": 2
}

MULTA_POR_DIA = 500
MULTA_MAXIMA = 50000
DESCUENTO_ESTUDIANTE = 0.5

CATEGORIAS_VALIDAS = ["Ficción", "No Ficción", "Académico", "Referencia", "Infantil"]
TIPOS_USUARIO = ["Estudiante", "Profesor", "Personal"]

# ============================================
# CÓDIGOS DE ERROR (sin usar clases/excepciones)
# ============================================
# Los errores se manejan mediante diccionarios con estructura:
# {"exito": False, "error": "mensaje de error"}
# Los éxitos se manejan con:
# {"exito": True, "datos": resultado}

# ============================================
# FUNCIONES DE VALIDACIÓN
# ============================================
def validar_isbn(isbn: str) -> bool:
    """Valida ISBN de 13 dígitos numéricos."""
    isbn_limpio = isbn.replace('-', '')
    return len(isbn_limpio) == 13 and isbn_limpio.isdigit()

def validar_email(email: str) -> bool:
    """Valida formato básico de email."""
    # Debe contener exactamente un @
    if email.count('@') != 1:
        return False

    # Separar en parte local y dominio
    partes = email.split('@')
    local, dominio = partes[0], partes[1]

    # Validar parte local (no vacía)
    if not local or len(local) > 64:
        return False

    # Validar dominio (debe tener al menos un punto y no estar vacío)
    if not dominio or '.' not in dominio:
        return False

    # Separar dominio en nombre y extensión
    partes_dominio = dominio.rsplit('.', 1)
    if len(partes_dominio) != 2:
        return False

    nombre_dom, extension = partes_dominio[0], partes_dominio[1]

    # Validar que la extensión tenga al menos 2 caracteres
    if len(extension) < 2:
        return False

    # Validar que no haya espacios
    if ' ' in email:
        return False

    return True

def validar_telefono(telefono: str) -> bool:
    """Valida teléfono (7-15 dígitos, puede incluir guiones)."""
    # Filtrar solo dígitos (eliminar guiones y espacios)
    digitos = ''.join(c for c in telefono if c.isdigit())
    return 7 <= len(digitos) <= 15

def validar_fecha(fecha: str) -> bool:
    """Valida formato de fecha YYYY-MM-DD."""
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def normalizar_texto(texto: str) -> str:
    """Normaliza texto: trim y espacios múltiples."""
    return " ".join(texto.split()).strip()

def buscar_insensible(texto: str, busqueda: str) -> bool:
    """Búsqueda case-insensitive."""
    return busqueda.casefold() in texto.casefold()

def validar_entero_positivo(valor: str) -> bool:
    """Valida que sea un entero positivo."""
    return valor.isdigit() and int(valor) > 0

def validar_anio(anio: int) -> bool:
    """Valida que el año esté entre 1450 y el año actual."""
    return 1450 <= anio <= datetime.now().year

# ============================================
# FUNCIONES DE UTILIDADES (FECHAS)
# ============================================
def fecha_actual() -> str:
    """Retorna fecha actual en formato YYYY-MM-DD."""
    return datetime.now().strftime("%Y-%m-%d")

def calcular_fecha_devolucion(tipo_usuario: str, fecha_inicio: str = None) -> str:
    """Calcula fecha de devolución según tipo de usuario."""
    if fecha_inicio is None:
        fecha_inicio = fecha_actual()

    fecha = datetime.strptime(fecha_inicio, "%Y-%m-%d")
    dias = PERIODOS_PRESTAMO.get(tipo_usuario, 15)
    fecha_devolucion = fecha + timedelta(days=dias)
    return fecha_devolucion.strftime("%Y-%m-%d")

def calcular_dias_retraso(fecha_prevista: str, fecha_real: str) -> int:
    """Calcula días de retraso entre dos fechas."""
    fecha_prev = datetime.strptime(fecha_prevista, "%Y-%m-%d")
    fecha_r = datetime.strptime(fecha_real, "%Y-%m-%d")
    diferencia = (fecha_r - fecha_prev).days
    return max(0, diferencia)

def fecha_vencida(fecha: str) -> bool:
    """Verifica si una fecha ya pasó."""
    fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")
    return fecha_obj < datetime.now()

# ============================================
# FUNCIONES DE PERSISTENCIA
# ============================================
def cargar_catalogo_csv(ruta: Path) -> dict:
    """Carga catálogo de libros desde CSV."""
    if not ruta.exists():
        return {}

    try:
        catalogo = {}
        with open(ruta, mode='r', encoding='utf-8', newline='') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                isbn = fila['isbn']
                catalogo[isbn] = {
                    'isbn': isbn,
                    'titulo': fila['titulo'],
                    'autor': fila['autor'],
                    'editorial': fila['editorial'],
                    'año': int(fila['año']),
                    'categoria': fila['categoria'],
                    'total_ejemplares': int(fila['total_ejemplares']),
                    'disponibles': int(fila['disponibles']),
                    'ubicacion': fila['ubicacion']
                }
        return catalogo
    except Exception as e:
        print(f"[Advertencia] Error al cargar {ruta.name}: {e}")
        return {}

def guardar_catalogo_csv(ruta: Path, catalogo: dict) -> bool:
    """Guarda catálogo de libros en CSV."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        campos = ['isbn', 'titulo', 'autor', 'editorial', 'año', 'categoria',
                  'total_ejemplares', 'disponibles', 'ubicacion']

        with open(ruta, mode='w', encoding='utf-8', newline='') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for libro in catalogo.values():
                escritor.writerow(libro)
        return True
    except Exception as e:
        print(f"[Error] No se pudo guardar {ruta.name}: {e}")
        return False

def cargar_usuarios_csv(ruta: Path) -> dict:
    """Carga usuarios desde CSV."""
    if not ruta.exists():
        return {}

    try:
        usuarios = {}
        with open(ruta, mode='r', encoding='utf-8', newline='') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                id_usuario = fila['id_usuario']
                usuarios[id_usuario] = {
                    'id_usuario': id_usuario,
                    'nombre': fila['nombre'],
                    'tipo': fila['tipo'],
                    'email': fila['email'],
                    'telefono': fila['telefono'],
                    'estado': fila['estado'],
                    'limite_prestamos': int(fila['limite_prestamos']),
                    'fecha_registro': fila['fecha_registro']
                }
        return usuarios
    except Exception as e:
        print(f"[Advertencia] Error al cargar {ruta.name}: {e}")
        return {}

def guardar_usuarios_csv(ruta: Path, usuarios: dict) -> bool:
    """Guarda usuarios en CSV."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        campos = ['id_usuario', 'nombre', 'tipo', 'email', 'telefono',
                  'estado', 'limite_prestamos', 'fecha_registro']

        with open(ruta, mode='w', encoding='utf-8', newline='') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for usuario in usuarios.values():
                escritor.writerow(usuario)
        return True
    except Exception as e:
        print(f"[Error] No se pudo guardar {ruta.name}: {e}")
        return False

def cargar_prestamos_csv(ruta: Path) -> list:
    """Carga préstamos desde CSV."""
    if not ruta.exists():
        return []

    try:
        prestamos = []
        with open(ruta, mode='r', encoding='utf-8', newline='') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                prestamo = {
                    'id_prestamo': fila['id_prestamo'],
                    'id_usuario': fila['id_usuario'],
                    'isbn_libro': fila['isbn_libro'],
                    'fecha_prestamo': fila['fecha_prestamo'],
                    'fecha_devolucion_prevista': fila['fecha_devolucion_prevista'],
                    'fecha_devolucion_real': fila['fecha_devolucion_real'] if fila['fecha_devolucion_real'] else None,
                    'estado': fila['estado'],
                    'multa': float(fila['multa']),
                    'dias_retraso': int(fila['dias_retraso'])
                }
                prestamos.append(prestamo)
        return prestamos
    except Exception as e:
        print(f"[Advertencia] Error al cargar {ruta.name}: {e}")
        return []

def guardar_prestamos_csv(ruta: Path, prestamos: list) -> bool:
    """Guarda préstamos en CSV."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        campos = ['id_prestamo', 'id_usuario', 'isbn_libro', 'fecha_prestamo',
                  'fecha_devolucion_prevista', 'fecha_devolucion_real', 'estado',
                  'multa', 'dias_retraso']

        with open(ruta, mode='w', encoding='utf-8', newline='') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for prestamo in prestamos:
                fila = prestamo.copy()
                if fila['fecha_devolucion_real'] is None:
                    fila['fecha_devolucion_real'] = ''
                escritor.writerow(fila)
        return True
    except Exception as e:
        print(f"[Error] No se pudo guardar {ruta.name}: {e}")
        return False

def cargar_reservas_csv(ruta: Path) -> list:
    """Carga reservas desde CSV."""
    if not ruta.exists():
        return []

    try:
        reservas = []
        with open(ruta, mode='r', encoding='utf-8', newline='') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                reserva = {
                    'id_reserva': fila['id_reserva'],
                    'id_usuario': fila['id_usuario'],
                    'isbn_libro': fila['isbn_libro'],
                    'fecha_reserva': fila['fecha_reserva'],
                    'fecha_vencimiento': fila['fecha_vencimiento'],
                    'estado': fila['estado'],
                    'prioridad': int(fila['prioridad'])
                }
                reservas.append(reserva)
        return reservas
    except Exception as e:
        print(f"[Advertencia] Error al cargar {ruta.name}: {e}")
        return []

def guardar_reservas_csv(ruta: Path, reservas: list) -> bool:
    """Guarda reservas en CSV."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        campos = ['id_reserva', 'id_usuario', 'isbn_libro', 'fecha_reserva',
                  'fecha_vencimiento', 'estado', 'prioridad']

        with open(ruta, mode='w', encoding='utf-8', newline='') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for reserva in reservas:
                escritor.writerow(reserva)
        return True
    except Exception as e:
        print(f"[Error] No se pudo guardar {ruta.name}: {e}")
        return False

def cargar_multas_csv(ruta: Path) -> list:
    """Carga multas desde CSV."""
    if not ruta.exists():
        return []

    try:
        multas = []
        with open(ruta, mode='r', encoding='utf-8', newline='') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                multa = {
                    'id_multa': fila['id_multa'],
                    'id_usuario': fila['id_usuario'],
                    'id_prestamo': fila['id_prestamo'],
                    'monto': float(fila['monto']),
                    'motivo': fila['motivo'],
                    'dias_retraso': int(fila['dias_retraso']),
                    'fecha_generacion': fila['fecha_generacion'],
                    'estado': fila['estado'],
                    'fecha_pago': fila['fecha_pago'] if fila['fecha_pago'] else None
                }
                multas.append(multa)
        return multas
    except Exception as e:
        print(f"[Advertencia] Error al cargar {ruta.name}: {e}")
        return []

def guardar_multas_csv(ruta: Path, multas: list) -> bool:
    """Guarda multas en CSV."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        campos = ['id_multa', 'id_usuario', 'id_prestamo', 'monto', 'motivo',
                  'dias_retraso', 'fecha_generacion', 'estado', 'fecha_pago']

        with open(ruta, mode='w', encoding='utf-8', newline='') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for multa in multas:
                fila = multa.copy()
                if fila['fecha_pago'] is None:
                    fila['fecha_pago'] = ''
                escritor.writerow(fila)
        return True
    except Exception as e:
        print(f"[Error] No se pudo guardar {ruta.name}: {e}")
        return False

def cargar_datos() -> tuple:
    """Carga todos los datos desde archivos CSV."""
    catalogo = cargar_catalogo_csv(ARCHIVO_CATALOGO)
    usuarios = cargar_usuarios_csv(ARCHIVO_USUARIOS)
    prestamos = cargar_prestamos_csv(ARCHIVO_PRESTAMOS)
    reservas = cargar_reservas_csv(ARCHIVO_RESERVAS)
    multas = cargar_multas_csv(ARCHIVO_MULTAS)
    return catalogo, usuarios, prestamos, reservas, multas

def guardar_datos(catalogo: dict, usuarios: dict, prestamos: list,
                  reservas: list, multas: list) -> bool:
    """Guarda todos los datos en sus respectivos archivos CSV."""
    resultado = True
    resultado &= guardar_catalogo_csv(ARCHIVO_CATALOGO, catalogo)
    resultado &= guardar_usuarios_csv(ARCHIVO_USUARIOS, usuarios)
    resultado &= guardar_prestamos_csv(ARCHIVO_PRESTAMOS, prestamos)
    resultado &= guardar_reservas_csv(ARCHIVO_RESERVAS, reservas)
    resultado &= guardar_multas_csv(ARCHIVO_MULTAS, multas)

    if resultado:
        print("[OK] Todos los datos guardados correctamente.")
    return resultado

def crear_backup() -> str:
    """Crea backup completo con timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta_backup = Path(f"backup_{timestamp}")
    ruta_backup.mkdir(exist_ok=True)

    try:
        import shutil
        if RUTA_DATOS.exists():
            shutil.copytree(RUTA_DATOS, ruta_backup / "data", dirs_exist_ok=True)
        print(f"[OK] Backup creado en: {ruta_backup}")
        return str(ruta_backup)
    except Exception as e:
        print(f"[Error] No se pudo crear backup: {e}")
        return ""

# ============================================
# GESTIÓN DEL CATÁLOGO DE LIBROS
# ============================================
def agregar_libro(catalogo: dict, datos_libro: dict) -> bool:
    """Agrega un nuevo libro al catálogo con validaciones."""
    isbn = datos_libro.get("isbn", "").replace('-', '')

    if not validar_isbn(isbn):
        print("[ERROR] ISBN inválido (debe ser 13 dígitos).")
        return False

    if isbn in catalogo:
        print(f"[ERROR] Ya existe un libro con ISBN {isbn}.")
        return False

    titulo = normalizar_texto(datos_libro.get("titulo", ""))
    if not titulo or len(titulo) > 200:
        print("[ERROR] Título inválido (no puede estar vacío ni exceder 200 caracteres).")
        return False

    autor = normalizar_texto(datos_libro.get("autor", ""))
    if not autor or len(autor) > 100:
        print("[ERROR] Autor inválido (no puede estar vacío ni exceder 100 caracteres).")
        return False

    anio = datos_libro.get("año", 0)
    if not isinstance(anio, int) or not validar_anio(anio):
        print(f"[ERROR] Año inválido (debe estar entre 1450 y {datetime.now().year}).")
        return False

    categoria = datos_libro.get("categoria", "")
    if categoria not in CATEGORIAS_VALIDAS:
        print(f"[ERROR] Categoría inválida. Opciones: {', '.join(CATEGORIAS_VALIDAS)}")
        return False

    total_ejemplares = datos_libro.get("total_ejemplares", 0)
    if not isinstance(total_ejemplares, int) or total_ejemplares <= 0:
        print("[ERROR] Total de ejemplares debe ser mayor a 0.")
        return False

    catalogo[isbn] = {
        "isbn": isbn,
        "titulo": titulo,
        "autor": autor,
        "editorial": normalizar_texto(datos_libro.get("editorial", "Desconocida")),
        "año": anio,
        "categoria": categoria,
        "total_ejemplares": total_ejemplares,
        "disponibles": datos_libro.get("disponibles", total_ejemplares),
        "ubicacion": datos_libro.get("ubicacion", "Sin asignar")
    }

    print(f"[OK] Libro '{titulo}' agregado correctamente.")
    return True

def buscar_libro(catalogo: dict, isbn: str) -> dict | None:
    """Busca un libro por ISBN."""
    isbn_limpio = isbn.replace('-', '')
    return catalogo.get(isbn_limpio)

def buscar_por_titulo(catalogo: dict, titulo: str) -> list:
    """Busca libros por título (búsqueda parcial insensible)."""
    resultados = []
    for libro in catalogo.values():
        if buscar_insensible(libro["titulo"], titulo):
            resultados.append(libro)
    return resultados

def listar_catalogo(catalogo: dict, filtro: str = "todos") -> list:
    """Lista libros con filtros: todos, disponibles, agotados, categoria."""
    libros = list(catalogo.values())

    match filtro:
        case "disponibles":
            return [libro for libro in libros if libro["disponibles"] > 0]
        case "agotados":
            return [libro for libro in libros if libro["disponibles"] == 0]
        case filtro if filtro in CATEGORIAS_VALIDAS:
            return [libro for libro in libros if libro["categoria"] == filtro]
        case _:
            return libros

def actualizar_libro(catalogo: dict, isbn: str, datos: dict) -> bool:
    """Actualiza información de un libro existente."""
    isbn_limpio = isbn.replace('-', '')
    if isbn_limpio not in catalogo:
        print("[ERROR] Libro no encontrado.")
        return False

    libro = catalogo[isbn_limpio]

    for clave, valor in datos.items():
        if clave in ["titulo", "autor", "editorial"]:
            libro[clave] = normalizar_texto(str(valor))
        elif clave == "año" and validar_anio(int(valor)):
            libro[clave] = int(valor)
        elif clave == "categoria" and valor in CATEGORIAS_VALIDAS:
            libro[clave] = valor
        elif clave == "total_ejemplares" and int(valor) > 0:
            libro[clave] = int(valor)
        elif clave == "ubicacion":
            libro[clave] = str(valor)

    print(f"[OK] Libro '{libro['titulo']}' actualizado.")
    return True

def eliminar_libro(catalogo: dict, prestamos: list, isbn: str) -> bool:
    """Elimina libro (solo si no tiene préstamos activos)."""
    isbn_limpio = isbn.replace('-', '')
    if isbn_limpio not in catalogo:
        print("[ERROR] Libro no encontrado.")
        return False

    # Verificar préstamos activos
    prestamos_activos = [p for p in prestamos if p["isbn_libro"] == isbn_limpio and p["estado"] == "Activo"]
    if prestamos_activos:
        print(f"[ERROR] No se puede eliminar. Hay {len(prestamos_activos)} préstamo(s) activo(s).")
        return False

    titulo = catalogo[isbn_limpio]["titulo"]
    del catalogo[isbn_limpio]
    print(f"[OK] Libro '{titulo}' eliminado correctamente.")
    return True

# ============================================
# GESTIÓN DE USUARIOS
# ============================================
def generar_id_usuario(usuarios: dict) -> str:
    """Genera ID único autoincremental (U001, U002, etc.)."""
    if not usuarios:
        return "U001"

    numeros = []
    for id_usuario in usuarios.keys():
        if id_usuario.startswith("U") and id_usuario[1:].isdigit():
            numeros.append(int(id_usuario[1:]))

    if numeros:
        siguiente = max(numeros) + 1
    else:
        siguiente = 1

    return f"U{siguiente:03d}"

def registrar_usuario(usuarios: dict, datos: dict) -> bool:
    """Registra un nuevo usuario con validaciones."""
    nombre = normalizar_texto(datos.get("nombre", ""))
    if not nombre:
        print("[ERROR] Nombre no puede estar vacío.")
        return False

    tipo = datos.get("tipo", "")
    if tipo not in TIPOS_USUARIO:
        print(f"[ERROR] Tipo de usuario inválido. Opciones: {', '.join(TIPOS_USUARIO)}")
        return False

    email = datos.get("email", "")
    if not validar_email(email):
        print("[ERROR] Email con formato inválido.")
        return False

    telefono = datos.get("telefono", "")
    if not validar_telefono(telefono):
        print("[ERROR] Teléfono inválido (debe tener entre 7-15 dígitos).")
        return False

    id_usuario = generar_id_usuario(usuarios)

    usuarios[id_usuario] = {
        "id_usuario": id_usuario,
        "nombre": nombre,
        "tipo": tipo,
        "email": email,
        "telefono": telefono,
        "estado": "Activo",
        "limite_prestamos": LIMITES_PRESTAMO[tipo],
        "fecha_registro": fecha_actual()
    }

    print(f"[OK] Usuario '{nombre}' registrado con ID: {id_usuario}")
    return True

def buscar_usuario(usuarios: dict, id_usuario: str) -> dict | None:
    """Busca usuario por ID."""
    return usuarios.get(id_usuario)

def listar_usuarios(usuarios: dict, tipo: str = "todos") -> list:
    """Lista usuarios por tipo o todos."""
    lista = list(usuarios.values())

    if tipo == "todos":
        return lista
    elif tipo in TIPOS_USUARIO:
        return [u for u in lista if u["tipo"] == tipo]
    else:
        return lista

def actualizar_usuario(usuarios: dict, id_usuario: str, datos: dict) -> bool:
    """Actualiza información de usuario."""
    if id_usuario not in usuarios:
        print("[ERROR] Usuario no encontrado.")
        return False

    usuario = usuarios[id_usuario]

    for clave, valor in datos.items():
        if clave == "nombre":
            usuario[clave] = normalizar_texto(str(valor))
        elif clave == "email" and validar_email(valor):
            usuario[clave] = valor
        elif clave == "telefono" and validar_telefono(valor):
            usuario[clave] = valor
        elif clave == "tipo" and valor in TIPOS_USUARIO:
            usuario[clave] = valor
            usuario["limite_prestamos"] = LIMITES_PRESTAMO[valor]

    print(f"[OK] Usuario '{usuario['nombre']}' actualizado.")
    return True

def suspender_usuario(usuarios: dict, id_usuario: str, suspender: bool = True) -> bool:
    """Suspende o reactiva un usuario."""
    if id_usuario not in usuarios:
        print("[ERROR] Usuario no encontrado.")
        return False

    usuario = usuarios[id_usuario]
    if suspender:
        usuario["estado"] = "Suspendido"
        print(f"[OK] Usuario '{usuario['nombre']}' suspendido.")
    else:
        usuario["estado"] = "Activo"
        print(f"[OK] Usuario '{usuario['nombre']}' reactivado.")

    return True

def calcular_prestamos_activos(prestamos: list, id_usuario: str) -> int:
    """Cuenta préstamos activos de un usuario."""
    return sum(1 for p in prestamos if p["id_usuario"] == id_usuario and p["estado"] == "Activo")

# ============================================
# GESTIÓN DE PRÉSTAMOS
# ============================================
def generar_id_prestamo(prestamos: list) -> str:
    """Genera ID único autoincremental (P-000001, P-000002, etc.)."""
    if not prestamos:
        return "P-000001"

    numeros = []
    for prestamo in prestamos:
        id_p = prestamo.get("id_prestamo", "")
        if id_p.startswith("P-") and id_p[2:].isdigit():
            numeros.append(int(id_p[2:]))

    if numeros:
        siguiente = max(numeros) + 1
    else:
        siguiente = 1

    return f"P-{siguiente:06d}"

def realizar_prestamo(catalogo: dict, usuarios: dict, prestamos: list,
                     id_usuario: str, isbn: str) -> dict | None:
    """Realiza un préstamo con todas las validaciones."""
    # Validar usuario
    usuario = buscar_usuario(usuarios, id_usuario)
    if not usuario:
        print(f"[ERROR] Usuario {id_usuario} no encontrado.")
        return None

    if usuario["estado"] == "Suspendido":
        print(f"[ERROR] Usuario {usuario['nombre']} está suspendido.")
        return None

    # Validar límite de préstamos
    prestamos_activos = calcular_prestamos_activos(prestamos, id_usuario)
    if prestamos_activos >= usuario["limite_prestamos"]:
        print(f"[ERROR] Usuario ha alcanzado su límite de {usuario['limite_prestamos']} préstamos.")
        return None

    # Validar libro
    isbn_limpio = isbn.replace('-', '')
    libro = buscar_libro(catalogo, isbn_limpio)
    if not libro:
        print(f"[ERROR] Libro con ISBN {isbn} no encontrado.")
        return None

    if libro["disponibles"] <= 0:
        print(f"[ERROR] No hay ejemplares disponibles de '{libro['titulo']}'.")
        return None

    # Crear préstamo
    id_prestamo = generar_id_prestamo(prestamos)
    fecha_prestamo = fecha_actual()
    fecha_devolucion = calcular_fecha_devolucion(usuario["tipo"], fecha_prestamo)

    nuevo_prestamo = {
        "id_prestamo": id_prestamo,
        "id_usuario": id_usuario,
        "isbn_libro": isbn_limpio,
        "fecha_prestamo": fecha_prestamo,
        "fecha_devolucion_prevista": fecha_devolucion,
        "fecha_devolucion_real": None,
        "estado": "Activo",
        "multa": 0.0,
        "dias_retraso": 0
    }

    prestamos.append(nuevo_prestamo)
    libro["disponibles"] -= 1

    print(f"[OK] Préstamo realizado exitosamente.")
    print(f"   ID Préstamo: {id_prestamo}")
    print(f"   Libro: {libro['titulo']}")
    print(f"   Usuario: {usuario['nombre']}")
    print(f"   Fecha de devolución: {fecha_devolucion}")

    return nuevo_prestamo

def devolver_libro(catalogo: dict, prestamos: list, multas: list,
                  reservas: list, id_prestamo: str) -> dict | None:
    """Procesa devolución de libro con cálculo de multas."""
    prestamo = buscar_prestamo(prestamos, id_prestamo)
    if not prestamo:
        print(f"[ERROR] Préstamo {id_prestamo} no encontrado.")
        return None

    if prestamo["estado"] != "Activo":
        print(f"[ERROR] El préstamo ya fue devuelto.")
        return None

    # Actualizar préstamo
    fecha_devolucion_real = fecha_actual()
    prestamo["fecha_devolucion_real"] = fecha_devolucion_real
    prestamo["estado"] = "Devuelto"

    # Calcular retraso y multa
    dias_retraso = calcular_dias_retraso(prestamo["fecha_devolucion_prevista"], fecha_devolucion_real)
    prestamo["dias_retraso"] = dias_retraso

    multa = 0.0
    if dias_retraso > 0:
        # Buscar usuario para aplicar descuento si es estudiante
        multa = dias_retraso * MULTA_POR_DIA
        multa = min(multa, MULTA_MAXIMA)
        prestamo["multa"] = multa

        # Registrar multa
        registrar_multa(multas, prestamo["id_usuario"], id_prestamo, multa, dias_retraso)

    # Actualizar disponibilidad del libro
    libro = buscar_libro(catalogo, prestamo["isbn_libro"])
    if libro:
        libro["disponibles"] += 1

        # Notificar si hay reservas pendientes
        usuarios_notificar = notificar_disponibilidad(reservas, catalogo, prestamo["isbn_libro"])
        if usuarios_notificar:
            print(f"\n[NOTIFICACION] Hay {len(usuarios_notificar)} reserva(s) pendiente(s) para este libro.")

    print(f"[OK] Devolución procesada correctamente.")
    if multa > 0:
        print(f"   [ADVERTENCIA] Multa generada: ${multa:.2f} ({dias_retraso} día(s) de retraso)")

    return prestamo

def renovar_prestamo(prestamos: list, id_prestamo: str, dias_adicionales: int = None) -> bool:
    """Renueva un préstamo por días adicionales."""
    prestamo = buscar_prestamo(prestamos, id_prestamo)
    if not prestamo:
        print(f"[ERROR] Préstamo {id_prestamo} no encontrado.")
        return False

    if prestamo["estado"] != "Activo":
        print(f"[ERROR] Solo se pueden renovar préstamos activos.")
        return False

    if dias_adicionales is None:
        dias_adicionales = 7  # Por defecto 7 días

    fecha_prev = datetime.strptime(prestamo["fecha_devolucion_prevista"], "%Y-%m-%d")
    nueva_fecha = fecha_prev + timedelta(days=dias_adicionales)
    prestamo["fecha_devolucion_prevista"] = nueva_fecha.strftime("%Y-%m-%d")

    print(f"[OK] Préstamo renovado hasta {prestamo['fecha_devolucion_prevista']}")
    return True

def listar_prestamos_activos(prestamos: list, filtro: dict = None) -> list:
    """Lista préstamos activos con filtros opcionales."""
    activos = [p for p in prestamos if p["estado"] == "Activo"]

    if filtro:
        if "id_usuario" in filtro:
            activos = [p for p in activos if p["id_usuario"] == filtro["id_usuario"]]
        if "isbn_libro" in filtro:
            activos = [p for p in activos if p["isbn_libro"] == filtro["isbn_libro"]]

    return activos

def buscar_prestamo(prestamos: list, id_prestamo: str) -> dict | None:
    """Busca préstamo por ID."""
    for prestamo in prestamos:
        if prestamo["id_prestamo"] == id_prestamo:
            return prestamo
    return None

def listar_vencidos(prestamos: list) -> list:
    """Lista todos los préstamos vencidos."""
    fecha_hoy = fecha_actual()
    vencidos = []

    for prestamo in prestamos:
        if prestamo["estado"] == "Activo":
            if fecha_vencida(prestamo["fecha_devolucion_prevista"]):
                prestamo["estado"] = "Vencido"
                vencidos.append(prestamo)

    return vencidos

# ============================================
# GESTIÓN DE MULTAS
# ============================================
def generar_id_multa(multas: list) -> str:
    """Genera ID único autoincremental (M-000001, M-000002, etc.)."""
    if not multas:
        return "M-000001"

    numeros = []
    for multa in multas:
        id_m = multa.get("id_multa", "")
        if id_m.startswith("M-") and id_m[2:].isdigit():
            numeros.append(int(id_m[2:]))

    if numeros:
        siguiente = max(numeros) + 1
    else:
        siguiente = 1

    return f"M-{siguiente:06d}"

def calcular_multa(fecha_prevista: str, fecha_real: str, tipo_usuario: str,
                  es_primera_multa: bool = False) -> float:
    """Calcula multa por días de retraso con descuentos."""
    dias_retraso = calcular_dias_retraso(fecha_prevista, fecha_real)
    if dias_retraso <= 0:
        return 0.0

    multa = dias_retraso * MULTA_POR_DIA

    # Descuento para estudiantes en primera multa
    if tipo_usuario == "Estudiante" and es_primera_multa:
        multa *= DESCUENTO_ESTUDIANTE

    # Aplicar multa máxima
    multa = min(multa, MULTA_MAXIMA)

    return multa

def registrar_multa(multas: list, id_usuario: str, id_prestamo: str,
                   monto: float, dias_retraso: int) -> dict:
    """Registra una nueva multa en el sistema."""
    id_multa = generar_id_multa(multas)

    nueva_multa = {
        "id_multa": id_multa,
        "id_usuario": id_usuario,
        "id_prestamo": id_prestamo,
        "monto": monto,
        "motivo": "Retraso en devolución",
        "dias_retraso": dias_retraso,
        "fecha_generacion": fecha_actual(),
        "estado": "Pendiente",
        "fecha_pago": None
    }

    multas.append(nueva_multa)
    return nueva_multa

def registrar_pago_multa(multas: list, id_multa: str) -> bool:
    """Marca una multa como pagada."""
    for multa in multas:
        if multa["id_multa"] == id_multa:
            if multa["estado"] == "Pagada":
                print("[ERROR] Esta multa ya fue pagada.")
                return False

            multa["estado"] = "Pagada"
            multa["fecha_pago"] = fecha_actual()
            print(f"[OK] Multa {id_multa} registrada como pagada (${multa['monto']:.2f}).")
            return True

    print(f"[ERROR] Multa {id_multa} no encontrada.")
    return False

def listar_multas_pendientes(multas: list, id_usuario: str = None) -> list:
    """Lista multas pendientes (todas o por usuario)."""
    pendientes = [m for m in multas if m["estado"] == "Pendiente"]

    if id_usuario:
        pendientes = [m for m in pendientes if m["id_usuario"] == id_usuario]

    return pendientes

def calcular_total_multas_pendientes(multas: list, id_usuario: str) -> float:
    """Suma todas las multas pendientes de un usuario."""
    pendientes = listar_multas_pendientes(multas, id_usuario)
    return sum(m["monto"] for m in pendientes)

# ============================================
# GESTIÓN DE RESERVAS
# ============================================
def generar_id_reserva(reservas: list) -> str:
    """Genera ID único autoincremental (R-000001, R-000002, etc.)."""
    if not reservas:
        return "R-000001"

    numeros = []
    for reserva in reservas:
        id_r = reserva.get("id_reserva", "")
        if id_r.startswith("R-") and id_r[2:].isdigit():
            numeros.append(int(id_r[2:]))

    if numeros:
        siguiente = max(numeros) + 1
    else:
        siguiente = 1

    return f"R-{siguiente:06d}"

def crear_reserva(reservas: list, usuarios: dict, catalogo: dict,
                 prestamos: list, id_usuario: str, isbn: str) -> dict | None:
    """Crea una reserva si el libro está agotado."""
    # Validar usuario
    usuario = buscar_usuario(usuarios, id_usuario)
    if not usuario:
        print(f"[ERROR] Usuario {id_usuario} no encontrado.")
        return None

    # Validar libro
    isbn_limpio = isbn.replace('-', '')
    libro = buscar_libro(catalogo, isbn_limpio)
    if not libro:
        print(f"[ERROR] Libro con ISBN {isbn} no encontrado.")
        return None

    # Verificar si hay ejemplares disponibles
    if libro["disponibles"] > 0:
        print(f"[ERROR] El libro '{libro['titulo']}' tiene ejemplares disponibles.")
        print("   Use la opción de préstamo en lugar de reserva.")
        return None

    # Verificar si el usuario ya tiene el libro prestado
    prestamos_usuario = [p for p in prestamos
                         if p["id_usuario"] == id_usuario
                         and p["isbn_libro"] == isbn_limpio
                         and p["estado"] == "Activo"]
    if prestamos_usuario:
        print(f"[ERROR] El usuario ya tiene este libro prestado.")
        return None

    # Verificar si el usuario ya tiene reserva activa del mismo libro
    reservas_activas = [r for r in reservas
                       if r["id_usuario"] == id_usuario
                       and r["isbn_libro"] == isbn_limpio
                       and r["estado"] == "Activa"]
    if reservas_activas:
        print(f"[ERROR] El usuario ya tiene una reserva activa de este libro.")
        return None

    # Calcular prioridad (orden en la cola)
    reservas_libro = [r for r in reservas
                     if r["isbn_libro"] == isbn_limpio
                     and r["estado"] == "Activa"]
    prioridad = len(reservas_libro) + 1

    # Crear reserva
    id_reserva = generar_id_reserva(reservas)
    fecha_reserva = fecha_actual()
    fecha_venc = datetime.strptime(fecha_reserva, "%Y-%m-%d") + timedelta(days=7)

    nueva_reserva = {
        "id_reserva": id_reserva,
        "id_usuario": id_usuario,
        "isbn_libro": isbn_limpio,
        "fecha_reserva": fecha_reserva,
        "fecha_vencimiento": fecha_venc.strftime("%Y-%m-%d"),
        "estado": "Activa",
        "prioridad": prioridad
    }

    reservas.append(nueva_reserva)

    print(f"[OK] Reserva creada exitosamente.")
    print(f"   ID Reserva: {id_reserva}")
    print(f"   Libro: {libro['titulo']}")
    print(f"   Posición en cola: {prioridad}")
    print(f"   Tiene 7 días para retirar cuando esté disponible.")

    return nueva_reserva

def notificar_disponibilidad(reservas: list, catalogo: dict, isbn: str) -> list:
    """Notifica al primer usuario en cola cuando se devuelve un libro."""
    isbn_limpio = isbn.replace('-', '')
    libro = buscar_libro(catalogo, isbn_limpio)

    if not libro or libro["disponibles"] <= 0:
        return []

    # Obtener reservas activas ordenadas por prioridad
    reservas_libro = [r for r in reservas
                     if r["isbn_libro"] == isbn_limpio
                     and r["estado"] == "Activa"]

    # Ordenar por prioridad manualmente (bubble sort simple)
    n = len(reservas_libro)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if reservas_libro[j]["prioridad"] > reservas_libro[j + 1]["prioridad"]:
                reservas_libro[j], reservas_libro[j + 1] = reservas_libro[j + 1], reservas_libro[j]
            j += 1
        i += 1

    usuarios_notificar = []
    for reserva in reservas_libro[:libro["disponibles"]]:
        usuarios_notificar.append(reserva["id_usuario"])

    return usuarios_notificar

def cumplir_reserva(reservas: list, id_reserva: str) -> bool:
    """Marca reserva como cumplida (se convirtió en préstamo)."""
    for reserva in reservas:
        if reserva["id_reserva"] == id_reserva:
            if reserva["estado"] != "Activa":
                print(f"[ERROR] La reserva no está activa.")
                return False

            reserva["estado"] = "Cumplida"
            print(f"[OK] Reserva {id_reserva} cumplida.")
            return True

    print(f"[ERROR] Reserva {id_reserva} no encontrada.")
    return False

def cancelar_reserva(reservas: list, id_reserva: str) -> bool:
    """Cancela una reserva activa."""
    for reserva in reservas:
        if reserva["id_reserva"] == id_reserva:
            if reserva["estado"] != "Activa":
                print(f"[ERROR] La reserva no está activa.")
                return False

            reserva["estado"] = "Cancelada"
            print(f"[OK] Reserva {id_reserva} cancelada.")
            return True

    print(f"[ERROR] Reserva {id_reserva} no encontrada.")
    return False

def listar_reservas_activas(reservas: list, filtro: dict = None) -> list:
    """Lista reservas activas con filtros."""
    activas = [r for r in reservas if r["estado"] == "Activa"]

    if filtro:
        if "id_usuario" in filtro:
            activas = [r for r in activas if r["id_usuario"] == filtro["id_usuario"]]
        if "isbn_libro" in filtro:
            activas = [r for r in activas if r["isbn_libro"] == filtro["isbn_libro"]]

    return activas

def obtener_cola_reservas(reservas: list, isbn: str) -> list:
    """Obtiene cola de reservas ordenada por prioridad para un libro."""
    isbn_limpio = isbn.replace('-', '')
    cola = [r for r in reservas
            if r["isbn_libro"] == isbn_limpio
            and r["estado"] == "Activa"]

    # Ordenar por prioridad manualmente (bubble sort simple)
    n = len(cola)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if cola[j]["prioridad"] > cola[j + 1]["prioridad"]:
                cola[j], cola[j + 1] = cola[j + 1], cola[j]
            j += 1
        i += 1

    return cola

def vencer_reservas_expiradas(reservas: list) -> int:
    """Marca como vencidas las reservas que excedieron 7 días."""
    fecha_hoy = fecha_actual()
    vencidas = 0

    for reserva in reservas:
        if reserva["estado"] == "Activa":
            if fecha_vencida(reserva["fecha_vencimiento"]):
                reserva["estado"] = "Vencida"
                vencidas += 1

    if vencidas > 0:
        print(f"[OK] {vencidas} reserva(s) marcada(s) como vencidas.")
    else:
        print("[INFO] No hay reservas vencidas.")

    return vencidas

# ============================================
# SISTEMA DE REPORTES
# ============================================
def reporte_libros_mas_prestados(prestamos: list, catalogo: dict, top: int = 10) -> list:
    """Retorna los libros más prestados ordenados por cantidad."""
    conteo = {}

    for prestamo in prestamos:
        isbn = prestamo["isbn_libro"]
        conteo[isbn] = conteo.get(isbn, 0) + 1

    # Convertir a lista de tuplas y ordenar manualmente (bubble sort)
    ordenados = list(conteo.items())
    n = len(ordenados)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if ordenados[j][1] < ordenados[j + 1][1]:  # Orden descendente
                ordenados[j], ordenados[j + 1] = ordenados[j + 1], ordenados[j]
            j += 1
        i += 1

    resultado = []
    contador = 0
    for isbn, cantidad in ordenados:
        if contador >= top:
            break
        libro = buscar_libro(catalogo, isbn)
        if libro:
            resultado.append({
                "titulo": libro["titulo"],
                "autor": libro["autor"],
                "categoria": libro["categoria"],
                "prestamos": cantidad
            })
        contador += 1

    return resultado

def reporte_usuarios_mas_activos(prestamos: list, usuarios: dict, top: int = 10) -> list:
    """Retorna usuarios más activos por cantidad de préstamos."""
    conteo = {}

    for prestamo in prestamos:
        id_usuario = prestamo["id_usuario"]
        conteo[id_usuario] = conteo.get(id_usuario, 0) + 1

    # Convertir a lista de tuplas y ordenar manualmente (bubble sort)
    ordenados = list(conteo.items())
    n = len(ordenados)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if ordenados[j][1] < ordenados[j + 1][1]:  # Orden descendente
                ordenados[j], ordenados[j + 1] = ordenados[j + 1], ordenados[j]
            j += 1
        i += 1

    resultado = []
    contador = 0
    for id_usuario, cantidad in ordenados:
        if contador >= top:
            break
        usuario = buscar_usuario(usuarios, id_usuario)
        if usuario:
            activos = calcular_prestamos_activos(prestamos, id_usuario)
            resultado.append({
                "nombre": usuario["nombre"],
                "tipo": usuario["tipo"],
                "total_prestamos": cantidad,
                "prestamos_activos": activos
            })
        contador += 1

    return resultado

def reporte_libros_nunca_prestados(catalogo: dict, prestamos: list) -> list:
    """Identifica libros que nunca han sido prestados."""
    isbns_prestados = set(p["isbn_libro"] for p in prestamos)

    nunca_prestados = []
    for isbn, libro in catalogo.items():
        if isbn not in isbns_prestados:
            nunca_prestados.append({
                "titulo": libro["titulo"],
                "autor": libro["autor"],
                "categoria": libro["categoria"],
                "año": libro["año"]
            })

    return nunca_prestados

def reporte_prestamos_vencidos(prestamos: list, usuarios: dict, catalogo: dict) -> list:
    """Lista préstamos vencidos con información del usuario y libro."""
    vencidos = listar_vencidos(prestamos)

    resultado = []
    for prestamo in vencidos:
        usuario = buscar_usuario(usuarios, prestamo["id_usuario"])
        libro = buscar_libro(catalogo, prestamo["isbn_libro"])

        if usuario and libro:
            dias_retraso = calcular_dias_retraso(
                prestamo["fecha_devolucion_prevista"],
                fecha_actual()
            )
            multa = calcular_multa(
                prestamo["fecha_devolucion_prevista"],
                fecha_actual(),
                usuario["tipo"]
            )

            resultado.append({
                "id_prestamo": prestamo["id_prestamo"],
                "usuario": usuario["nombre"],
                "libro": libro["titulo"],
                "fecha_prevista": prestamo["fecha_devolucion_prevista"],
                "dias_retraso": dias_retraso,
                "multa_estimada": multa
            })

    return resultado

def reporte_multas_totales(multas: list, periodo: tuple = None) -> dict:
    """Calcula estadísticas de multas."""
    multas_filtradas = multas

    if periodo:
        fecha_inicio, fecha_fin = periodo
        multas_filtradas = [
            m for m in multas
            if fecha_inicio <= m["fecha_generacion"] <= fecha_fin
        ]

    total_multas = len(multas_filtradas)
    pagadas = [m for m in multas_filtradas if m["estado"] == "Pagada"]
    pendientes = [m for m in multas_filtradas if m["estado"] == "Pendiente"]

    monto_total = sum(m["monto"] for m in multas_filtradas)
    monto_pagado = sum(m["monto"] for m in pagadas)
    monto_pendiente = sum(m["monto"] for m in pendientes)

    return {
        "total_multas": total_multas,
        "multas_pagadas": len(pagadas),
        "multas_pendientes": len(pendientes),
        "monto_total": monto_total,
        "monto_pagado": monto_pagado,
        "monto_pendiente": monto_pendiente
    }

def reporte_ocupacion_biblioteca(catalogo: dict, prestamos: list) -> dict:
    """Calcula porcentaje de ocupación."""
    total_ejemplares = sum(libro["total_ejemplares"] for libro in catalogo.values())
    total_disponibles = sum(libro["disponibles"] for libro in catalogo.values())
    total_prestados = total_ejemplares - total_disponibles

    porcentaje_ocupacion = (total_prestados / total_ejemplares * 100) if total_ejemplares > 0 else 0

    return {
        "total_ejemplares": total_ejemplares,
        "ejemplares_prestados": total_prestados,
        "ejemplares_disponibles": total_disponibles,
        "porcentaje_ocupacion": porcentaje_ocupacion
    }

# ============================================
# FUNCIONES DE INPUT INTERACTIVO
# ============================================
def leer_input(mensaje: str, validador=None, requerido: bool = True) -> str | None:
    """Lee input del usuario con validación opcional."""
    while True:
        valor = input(mensaje).strip()

        if not valor:
            if not requerido:
                return None
            print("[ERROR] Este campo no puede estar vacío.")
            continue

        if validador is None or validador(valor):
            return valor

        print("[ERROR] Valor inválido. Intente nuevamente.")

def confirmar(mensaje: str) -> bool:
    """Solicita confirmación sí/no."""
    respuesta = leer_input(f"{mensaje} (s/n): ").lower()
    return respuesta in ['s', 'si', 'sí', 'y', 'yes']

# ============================================
# MENÚS Y UI
# ============================================
def mostrar_menu_principal():
    """Muestra el menú principal del sistema."""
    print("\n" + "="*50)
    print("  SISTEMA DE GESTIÓN DE BIBLIOTECA ESCOLAR")
    print("="*50)
    print("1. Gestión del Catálogo de Libros")
    print("2. Gestión de Usuarios")
    print("3. Gestión de Préstamos")
    print("4. Gestión de Multas")
    print("5. Gestión de Reservas")
    print("6. Reportes y Estadísticas")
    print("7. Guardar Datos y Crear Backup")
    print("0. Salir del Sistema")
    print("="*50)

def menu_gestion_catalogo(catalogo: dict, usuarios: dict, prestamos: list,
                         reservas: list, multas: list):
    """Submenú de gestión del catálogo de libros."""
    while True:
        print("\n--- GESTIÓN DEL CATÁLOGO ---")
        print("1. Agregar nuevo libro")
        print("2. Buscar libro por ISBN")
        print("3. Buscar libro por título")
        print("4. Listar catálogo completo")
        print("5. Listar libros disponibles")
        print("6. Listar libros agotados")
        print("7. Actualizar información de libro")
        print("8. Eliminar libro")
        print("9. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                print("\n--- AGREGAR NUEVO LIBRO ---")
                isbn = leer_input("ISBN (13 dígitos): ", validar_isbn)
                titulo = leer_input("Título: ")
                autor = leer_input("Autor: ")
                editorial = leer_input("Editorial: ")
                anio = int(leer_input("Año de publicación: ", validar_entero_positivo))

                print(f"\nCategorías disponibles: {', '.join(CATEGORIAS_VALIDAS)}")
                categoria = leer_input("Categoría: ")

                total_ejemplares = int(leer_input("Total de ejemplares: ", validar_entero_positivo))
                ubicacion = leer_input("Ubicación (opcional): ", requerido=False) or "Sin asignar"

                agregar_libro(catalogo, {
                    "isbn": isbn,
                    "titulo": titulo,
                    "autor": autor,
                    "editorial": editorial,
                    "año": anio,
                    "categoria": categoria,
                    "total_ejemplares": total_ejemplares,
                    "ubicacion": ubicacion
                })

            case "2":
                isbn = leer_input("ISBN a buscar: ")
                libro = buscar_libro(catalogo, isbn)
                if libro:
                    print(f"\n[LIBRO] Libro encontrado:")
                    for clave, valor in libro.items():
                        print(f"   {clave}: {valor}")
                else:
                    print("[ERROR] Libro no encontrado.")

            case "3":
                titulo = leer_input("Título a buscar (parcial): ")
                libros = buscar_por_titulo(catalogo, titulo)
                if libros:
                    print(f"\n[LIBRO] Se encontraron {len(libros)} libro(s):")
                    for libro in libros:
                        print(f"   - {libro['titulo']} ({libro['isbn']}) - {libro['autor']}")
                else:
                    print("[ERROR] No se encontraron libros con ese título.")

            case "4":
                libros = listar_catalogo(catalogo)
                if libros:
                    print(f"\n[LIBRO] CATÁLOGO COMPLETO ({len(libros)} libro(s)):")
                    libros.sort(key=lambda l: l["titulo"])
                    for libro in libros:
                        disponibilidad = "[OK]" if libro["disponibles"] > 0 else "[ERROR]"
                        print(f"   {disponibilidad} {libro['titulo']} - {libro['autor']}")
                        print(f"      ISBN: {libro['isbn']} | Disponibles: {libro['disponibles']}/{libro['total_ejemplares']}")
                else:
                    print("[INFO] El catálogo está vacío.")

            case "5":
                libros = listar_catalogo(catalogo, "disponibles")
                if libros:
                    print(f"\n[LIBRO] LIBROS DISPONIBLES ({len(libros)}):")
                    for libro in libros:
                        print(f"   [OK] {libro['titulo']} - Disponibles: {libro['disponibles']}")
                else:
                    print("[INFO] No hay libros disponibles.")

            case "6":
                libros = listar_catalogo(catalogo, "agotados")
                if libros:
                    print(f"\n[LIBRO] LIBROS AGOTADOS ({len(libros)}):")
                    for libro in libros:
                        print(f"   [ERROR] {libro['titulo']} - {libro['autor']}")
                else:
                    print("[INFO] No hay libros agotados.")

            case "7":
                isbn = leer_input("ISBN del libro a actualizar: ")
                libro = buscar_libro(catalogo, isbn)
                if not libro:
                    print("[ERROR] Libro no encontrado.")
                    continue

                print(f"\n[OK] Actualizar: {libro['titulo']}")
                print("   (Presione Enter para mantener el valor actual)")

                datos_actualizacion = {}
                nuevo_titulo = input(f"Título [{libro['titulo']}]: ").strip()
                if nuevo_titulo:
                    datos_actualizacion["titulo"] = nuevo_titulo

                nuevo_autor = input(f"Autor [{libro['autor']}]: ").strip()
                if nuevo_autor:
                    datos_actualizacion["autor"] = nuevo_autor

                if datos_actualizacion:
                    actualizar_libro(catalogo, isbn, datos_actualizacion)

            case "8":
                isbn = leer_input("ISBN del libro a eliminar: ")
                libro = buscar_libro(catalogo, isbn)
                if libro:
                    if confirmar(f"¿Confirma eliminación de '{libro['titulo']}'?"):
                        eliminar_libro(catalogo, prestamos, isbn)
                else:
                    print("[ERROR] Libro no encontrado.")

            case "9":
                break

            case _:
                print("[ERROR] Opción inválida.")

def menu_gestion_usuarios(catalogo: dict, usuarios: dict, prestamos: list,
                         reservas: list, multas: list):
    """Submenú de gestión de usuarios."""
    while True:
        print("\n--- GESTIÓN DE USUARIOS ---")
        print("1. Registrar nuevo usuario")
        print("2. Buscar usuario por ID")
        print("3. Listar todos los usuarios")
        print("4. Actualizar información de usuario")
        print("5. Suspender/Reactivar usuario")
        print("6. Ver préstamos de usuario")
        print("7. Ver multas de usuario")
        print("8. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                print("\n--- REGISTRAR NUEVO USUARIO ---")
                nombre = leer_input("Nombre completo: ")

                print(f"Tipos de usuario: {', '.join(TIPOS_USUARIO)}")
                tipo = leer_input("Tipo de usuario: ")

                email = leer_input("Email: ", validar_email)
                telefono = leer_input("Teléfono: ", validar_telefono)

                registrar_usuario(usuarios, {
                    "nombre": nombre,
                    "tipo": tipo,
                    "email": email,
                    "telefono": telefono
                })

            case "2":
                id_usuario = leer_input("ID de usuario: ").upper()
                usuario = buscar_usuario(usuarios, id_usuario)
                if usuario:
                    print(f"\n[USUARIO] Usuario encontrado:")
                    for clave, valor in usuario.items():
                        print(f"   {clave}: {valor}")

                    # Mostrar préstamos activos
                    activos = calcular_prestamos_activos(prestamos, id_usuario)
                    print(f"   Préstamos activos: {activos}/{usuario['limite_prestamos']}")
                else:
                    print("[ERROR] Usuario no encontrado.")

            case "3":
                lista = listar_usuarios(usuarios)
                if lista:
                    print(f"\n[USUARIOS] USUARIOS REGISTRADOS ({len(lista)}):")
                    for usuario in lista:
                        estado_icono = "[OK]" if usuario["estado"] == "Activo" else "[SUSPENDIDO]"
                        activos = calcular_prestamos_activos(prestamos, usuario["id_usuario"])
                        print(f"   {estado_icono} {usuario['id_usuario']} - {usuario['nombre']} ({usuario['tipo']})")
                        print(f"      Préstamos: {activos}/{usuario['limite_prestamos']} | Email: {usuario['email']}")
                else:
                    print("[INFO] No hay usuarios registrados.")

            case "4":
                id_usuario = leer_input("ID de usuario a actualizar: ").upper()
                usuario = buscar_usuario(usuarios, id_usuario)
                if not usuario:
                    print("[ERROR] Usuario no encontrado.")
                    continue

                print(f"\n[OK] Actualizar: {usuario['nombre']}")
                print("   (Presione Enter para mantener el valor actual)")

                datos_actualizacion = {}
                nuevo_email = input(f"Email [{usuario['email']}]: ").strip()
                if nuevo_email and validar_email(nuevo_email):
                    datos_actualizacion["email"] = nuevo_email

                nuevo_telefono = input(f"Teléfono [{usuario['telefono']}]: ").strip()
                if nuevo_telefono and validar_telefono(nuevo_telefono):
                    datos_actualizacion["telefono"] = nuevo_telefono

                if datos_actualizacion:
                    actualizar_usuario(usuarios, id_usuario, datos_actualizacion)

            case "5":
                id_usuario = leer_input("ID de usuario: ").upper()
                usuario = buscar_usuario(usuarios, id_usuario)
                if not usuario:
                    print("[ERROR] Usuario no encontrado.")
                    continue

                if usuario["estado"] == "Activo":
                    if confirmar(f"¿Suspender a {usuario['nombre']}?"):
                        suspender_usuario(usuarios, id_usuario, True)
                else:
                    if confirmar(f"¿Reactivar a {usuario['nombre']}?"):
                        suspender_usuario(usuarios, id_usuario, False)

            case "6":
                id_usuario = leer_input("ID de usuario: ").upper()
                prestamos_usuario = listar_prestamos_activos(prestamos, {"id_usuario": id_usuario})
                if prestamos_usuario:
                    print(f"\n[PRESTAMO] PRÉSTAMOS ACTIVOS DE {id_usuario} ({len(prestamos_usuario)}):")
                    for prestamo in prestamos_usuario:
                        libro = buscar_libro(catalogo, prestamo["isbn_libro"])
                        if libro:
                            print(f"   - {libro['titulo']}")
                            print(f"     ID: {prestamo['id_prestamo']} | Devolución: {prestamo['fecha_devolucion_prevista']}")
                else:
                    print("[INFO] El usuario no tiene préstamos activos.")

            case "7":
                id_usuario = leer_input("ID de usuario: ").upper()
                multas_usuario = listar_multas_pendientes(multas, id_usuario)
                if multas_usuario:
                    total = calcular_total_multas_pendientes(multas, id_usuario)
                    print(f"\n[MULTA] MULTAS PENDIENTES DE {id_usuario} ({len(multas_usuario)}):")
                    for multa in multas_usuario:
                        print(f"   - {multa['id_multa']}: ${multa['monto']:.2f}")
                        print(f"     {multa['dias_retraso']} días de retraso | Fecha: {multa['fecha_generacion']}")
                    print(f"\n   TOTAL PENDIENTE: ${total:.2f}")
                else:
                    print("[INFO] El usuario no tiene multas pendientes.")

            case "8":
                break

            case _:
                print("[ERROR] Opción inválida.")

def menu_gestion_prestamos(catalogo: dict, usuarios: dict, prestamos: list,
                          reservas: list, multas: list):
    """Submenú de gestión de préstamos."""
    while True:
        print("\n--- GESTIÓN DE PRÉSTAMOS ---")
        print("1. Realizar nuevo préstamo")
        print("2. Devolver libro")
        print("3. Renovar préstamo")
        print("4. Buscar préstamo por ID")
        print("5. Listar préstamos activos")
        print("6. Listar préstamos vencidos")
        print("7. Ver préstamos por usuario")
        print("8. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                print("\n--- REALIZAR NUEVO PRÉSTAMO ---")
                id_usuario = leer_input("ID de usuario: ").upper()
                isbn = leer_input("ISBN del libro: ")

                realizar_prestamo(catalogo, usuarios, prestamos, id_usuario, isbn)

            case "2":
                print("\n--- DEVOLVER LIBRO ---")
                id_prestamo = leer_input("ID de préstamo: ").upper()

                devolver_libro(catalogo, prestamos, multas, reservas, id_prestamo)

            case "3":
                print("\n--- RENOVAR PRÉSTAMO ---")
                id_prestamo = leer_input("ID de préstamo: ").upper()
                dias = input("Días adicionales (Enter para 7 días): ").strip()
                dias_adicionales = int(dias) if dias.isdigit() else 7

                renovar_prestamo(prestamos, id_prestamo, dias_adicionales)

            case "4":
                id_prestamo = leer_input("ID de préstamo: ").upper()
                prestamo = buscar_prestamo(prestamos, id_prestamo)
                if prestamo:
                    print(f"\n[PRESTAMO] Préstamo encontrado:")
                    for clave, valor in prestamo.items():
                        print(f"   {clave}: {valor}")

                    # Mostrar info del libro y usuario
                    libro = buscar_libro(catalogo, prestamo["isbn_libro"])
                    usuario = buscar_usuario(usuarios, prestamo["id_usuario"])
                    if libro:
                        print(f"\n   [LIBRO] Libro: {libro['titulo']}")
                    if usuario:
                        print(f"   [USUARIO] Usuario: {usuario['nombre']}")
                else:
                    print("[ERROR] Préstamo no encontrado.")

            case "5":
                activos = listar_prestamos_activos(prestamos)
                if activos:
                    print(f"\n[PRESTAMO] PRÉSTAMOS ACTIVOS ({len(activos)}):")
                    for prestamo in activos:
                        libro = buscar_libro(catalogo, prestamo["isbn_libro"])
                        usuario = buscar_usuario(usuarios, prestamo["id_usuario"])
                        if libro and usuario:
                            print(f"   - {prestamo['id_prestamo']}: {libro['titulo']}")
                            print(f"     Usuario: {usuario['nombre']} | Devolución: {prestamo['fecha_devolucion_prevista']}")
                else:
                    print("[INFO] No hay préstamos activos.")

            case "6":
                vencidos = listar_vencidos(prestamos)
                if vencidos:
                    print(f"\n[ADVERTENCIA] PRÉSTAMOS VENCIDOS ({len(vencidos)}):")
                    for prestamo in vencidos:
                        libro = buscar_libro(catalogo, prestamo["isbn_libro"])
                        usuario = buscar_usuario(usuarios, prestamo["id_usuario"])
                        if libro and usuario:
                            dias = calcular_dias_retraso(prestamo["fecha_devolucion_prevista"], fecha_actual())
                            print(f"   - {prestamo['id_prestamo']}: {libro['titulo']}")
                            print(f"     Usuario: {usuario['nombre']} | Retraso: {dias} días")
                else:
                    print("[INFO] No hay préstamos vencidos.")

            case "7":
                id_usuario = leer_input("ID de usuario: ").upper()
                prestamos_usuario = listar_prestamos_activos(prestamos, {"id_usuario": id_usuario})
                if prestamos_usuario:
                    print(f"\n[PRESTAMO] PRÉSTAMOS DE {id_usuario} ({len(prestamos_usuario)}):")
                    for prestamo in prestamos_usuario:
                        libro = buscar_libro(catalogo, prestamo["isbn_libro"])
                        if libro:
                            print(f"   - {prestamo['id_prestamo']}: {libro['titulo']}")
                            print(f"     Devolución: {prestamo['fecha_devolucion_prevista']}")
                else:
                    print("[INFO] El usuario no tiene préstamos activos.")

            case "8":
                break

            case _:
                print("[ERROR] Opción inválida.")

def menu_gestion_multas(catalogo: dict, usuarios: dict, prestamos: list,
                       reservas: list, multas: list):
    """Submenú de gestión de multas."""
    while True:
        print("\n--- GESTIÓN DE MULTAS ---")
        print("1. Ver multas pendientes (todas)")
        print("2. Ver multas de un usuario")
        print("3. Registrar pago de multa")
        print("4. Calcular total multas pendientes")
        print("5. Ver historial de multas pagadas")
        print("6. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                pendientes = listar_multas_pendientes(multas)
                if pendientes:
                    total = sum(m["monto"] for m in pendientes)
                    print(f"\n[MULTA] MULTAS PENDIENTES ({len(pendientes)}):")
                    for multa in pendientes:
                        usuario = buscar_usuario(usuarios, multa["id_usuario"])
                        nombre = usuario["nombre"] if usuario else multa["id_usuario"]
                        print(f"   - {multa['id_multa']}: ${multa['monto']:.2f}")
                        print(f"     Usuario: {nombre} | {multa['dias_retraso']} días de retraso")
                    print(f"\n   TOTAL: ${total:.2f}")
                else:
                    print("[INFO] No hay multas pendientes.")

            case "2":
                id_usuario = leer_input("ID de usuario: ").upper()
                multas_usuario = listar_multas_pendientes(multas, id_usuario)
                if multas_usuario:
                    total = calcular_total_multas_pendientes(multas, id_usuario)
                    print(f"\n[MULTA] MULTAS PENDIENTES DE {id_usuario} ({len(multas_usuario)}):")
                    for multa in multas_usuario:
                        print(f"   - {multa['id_multa']}: ${multa['monto']:.2f}")
                        print(f"     Préstamo: {multa['id_prestamo']} | {multa['dias_retraso']} días")
                    print(f"\n   TOTAL: ${total:.2f}")
                else:
                    print("[INFO] El usuario no tiene multas pendientes.")

            case "3":
                id_multa = leer_input("ID de multa: ").upper()

                # Buscar y mostrar info de la multa
                for multa in multas:
                    if multa["id_multa"] == id_multa:
                        usuario = buscar_usuario(usuarios, multa["id_usuario"])
                        if usuario:
                            print(f"\n[MULTA] Multa: {id_multa}")
                            print(f"   Usuario: {usuario['nombre']}")
                            print(f"   Monto: ${multa['monto']:.2f}")
                            print(f"   Días de retraso: {multa['dias_retraso']}")

                            if confirmar("¿Confirma el pago?"):
                                registrar_pago_multa(multas, id_multa)
                        break
                else:
                    print("[ERROR] Multa no encontrada.")

            case "4":
                id_usuario = leer_input("ID de usuario (o Enter para todas): ").upper()
                if id_usuario:
                    total = calcular_total_multas_pendientes(multas, id_usuario)
                    print(f"\n[MULTA] Total multas pendientes de {id_usuario}: ${total:.2f}")
                else:
                    pendientes = listar_multas_pendientes(multas)
                    total = sum(m["monto"] for m in pendientes)
                    print(f"\n[MULTA] Total multas pendientes (todas): ${total:.2f}")

            case "5":
                pagadas = [m for m in multas if m["estado"] == "Pagada"]
                if pagadas:
                    total = sum(m["monto"] for m in pagadas)
                    print(f"\n[OK] MULTAS PAGADAS ({len(pagadas)}):")
                    for multa in pagadas:
                        usuario = buscar_usuario(usuarios, multa["id_usuario"])
                        nombre = usuario["nombre"] if usuario else multa["id_usuario"]
                        print(f"   - {multa['id_multa']}: ${multa['monto']:.2f}")
                        print(f"     Usuario: {nombre} | Pagada: {multa['fecha_pago']}")
                    print(f"\n   TOTAL RECAUDADO: ${total:.2f}")
                else:
                    print("[INFO] No hay multas pagadas registradas.")

            case "6":
                break

            case _:
                print("[ERROR] Opción inválida.")

def menu_gestion_reservas(catalogo: dict, usuarios: dict, prestamos: list,
                         reservas: list, multas: list):
    """Submenú de gestión de reservas."""
    while True:
        print("\n--- GESTIÓN DE RESERVAS ---")
        print("1. Crear nueva reserva")
        print("2. Ver reservas activas")
        print("3. Ver cola de reservas de un libro")
        print("4. Cumplir reserva (convertir a préstamo)")
        print("5. Cancelar reserva")
        print("6. Vencer reservas expiradas")
        print("7. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                print("\n--- CREAR NUEVA RESERVA ---")
                id_usuario = leer_input("ID de usuario: ").upper()
                isbn = leer_input("ISBN del libro: ")

                crear_reserva(reservas, usuarios, catalogo, prestamos, id_usuario, isbn)

            case "2":
                activas = listar_reservas_activas(reservas)
                if activas:
                    print(f"\n[RESERVA] RESERVAS ACTIVAS ({len(activas)}):")
                    for reserva in activas:
                        libro = buscar_libro(catalogo, reserva["isbn_libro"])
                        usuario = buscar_usuario(usuarios, reserva["id_usuario"])
                        if libro and usuario:
                            print(f"   - {reserva['id_reserva']}: {libro['titulo']}")
                            print(f"     Usuario: {usuario['nombre']} | Prioridad: {reserva['prioridad']}")
                            print(f"     Vence: {reserva['fecha_vencimiento']}")
                else:
                    print("[INFO] No hay reservas activas.")

            case "3":
                isbn = leer_input("ISBN del libro: ")
                cola = obtener_cola_reservas(reservas, isbn)
                if cola:
                    libro = buscar_libro(catalogo, isbn)
                    nombre_libro = libro["titulo"] if libro else isbn
                    print(f"\n[RESERVA] COLA DE RESERVAS: {nombre_libro} ({len(cola)} reservas)")
                    for reserva in cola:
                        usuario = buscar_usuario(usuarios, reserva["id_usuario"])
                        nombre = usuario["nombre"] if usuario else reserva["id_usuario"]
                        print(f"   {reserva['prioridad']}. {reserva['id_reserva']} - {nombre}")
                        print(f"      Reservado: {reserva['fecha_reserva']} | Vence: {reserva['fecha_vencimiento']}")
                else:
                    print("[INFO] No hay reservas para este libro.")

            case "4":
                print("\n--- CUMPLIR RESERVA ---")
                print("(La reserva se marcará como cumplida y se realizará el préstamo)")
                id_reserva = leer_input("ID de reserva: ").upper()

                # Buscar reserva
                reserva = None
                for r in reservas:
                    if r["id_reserva"] == id_reserva:
                        reserva = r
                        break

                if not reserva:
                    print("[ERROR] Reserva no encontrada.")
                    continue

                if reserva["estado"] != "Activa":
                    print("[ERROR] La reserva no está activa.")
                    continue

                # Realizar préstamo
                prestamo = realizar_prestamo(
                    catalogo, usuarios, prestamos,
                    reserva["id_usuario"], reserva["isbn_libro"]
                )

                if prestamo:
                    cumplir_reserva(reservas, id_reserva)

            case "5":
                id_reserva = leer_input("ID de reserva a cancelar: ").upper()
                if confirmar("¿Confirma la cancelación?"):
                    cancelar_reserva(reservas, id_reserva)

            case "6":
                vencer_reservas_expiradas(reservas)

            case "7":
                break

            case _:
                print("[ERROR] Opción inválida.")

def menu_reportes(catalogo: dict, usuarios: dict, prestamos: list,
                 reservas: list, multas: list):
    """Submenú de reportes y estadísticas."""
    while True:
        print("\n--- REPORTES Y ESTADÍSTICAS ---")
        print("1. Libros más prestados")
        print("2. Usuarios más activos")
        print("3. Libros nunca prestados")
        print("4. Préstamos vencidos")
        print("5. Estadísticas de multas")
        print("6. Ocupación de la biblioteca")
        print("7. Volver al menú principal")

        opcion = input("\nOpción: ").strip()

        match opcion:
            case "1":
                top = input("Top (Enter para 10): ").strip()
                top_n = int(top) if top.isdigit() else 10

                reporte = reporte_libros_mas_prestados(prestamos, catalogo, top_n)
                if reporte:
                    print(f"\n[REPORTE] TOP {len(reporte)} LIBROS MÁS PRESTADOS:")
                    i = 1
                    for item in reporte:
                        print(f"   {i}. {item['titulo']} - {item['autor']}")
                        print(f"      Categoría: {item['categoria']} | Préstamos: {item['prestamos']}")
                        i += 1
                else:
                    print("[INFO] No hay datos de préstamos.")

            case "2":
                top = input("Top (Enter para 10): ").strip()
                top_n = int(top) if top.isdigit() else 10

                reporte = reporte_usuarios_mas_activos(prestamos, usuarios, top_n)
                if reporte:
                    print(f"\n[REPORTE] TOP {len(reporte)} USUARIOS MÁS ACTIVOS:")
                    i = 1
                    for item in reporte:
                        print(f"   {i}. {item['nombre']} ({item['tipo']})")
                        print(f"      Total préstamos: {item['total_prestamos']} | Activos: {item['prestamos_activos']}")
                        i += 1
                else:
                    print("[INFO] No hay datos de préstamos.")

            case "3":
                reporte = reporte_libros_nunca_prestados(catalogo, prestamos)
                if reporte:
                    print(f"\n[REPORTE] LIBROS NUNCA PRESTADOS ({len(reporte)}):")
                    for item in reporte:
                        print(f"   - {item['titulo']} - {item['autor']}")
                        print(f"     Categoría: {item['categoria']} | Año: {item['año']}")
                else:
                    print("[INFO] Todos los libros han sido prestados al menos una vez.")

            case "4":
                reporte = reporte_prestamos_vencidos(prestamos, usuarios, catalogo)
                if reporte:
                    print(f"\n[REPORTE] PRÉSTAMOS VENCIDOS ({len(reporte)}):")
                    for item in reporte:
                        print(f"   - {item['id_prestamo']}: {item['libro']}")
                        print(f"     Usuario: {item['usuario']}")
                        print(f"     Fecha prevista: {item['fecha_prevista']} | Retraso: {item['dias_retraso']} días")
                        print(f"     Multa estimada: ${item['multa_estimada']:.2f}")
                else:
                    print("[INFO] No hay préstamos vencidos.")

            case "5":
                stats = reporte_multas_totales(multas)
                print("\n[REPORTE] ESTADÍSTICAS DE MULTAS:")
                print(f"   Total multas generadas: {stats['total_multas']}")
                print(f"   Multas pagadas: {stats['multas_pagadas']}")
                print(f"   Multas pendientes: {stats['multas_pendientes']}")
                print(f"\n   Monto total generado: ${stats['monto_total']:.2f}")
                print(f"   Monto pagado: ${stats['monto_pagado']:.2f}")
                print(f"   Monto pendiente: ${stats['monto_pendiente']:.2f}")

            case "6":
                stats = reporte_ocupacion_biblioteca(catalogo, prestamos)
                print("\n[REPORTE] OCUPACIÓN DE LA BIBLIOTECA:")
                print(f"   Total ejemplares: {stats['total_ejemplares']}")
                print(f"   Ejemplares prestados: {stats['ejemplares_prestados']}")
                print(f"   Ejemplares disponibles: {stats['ejemplares_disponibles']}")
                print(f"   Porcentaje de ocupación: {stats['porcentaje_ocupacion']:.2f}%")

            case "7":
                break

            case _:
                print("[ERROR] Opción inválida.")

# ============================================
# FUNCIÓN PRINCIPAL
# ============================================
def main():
    """Punto de entrada del programa."""
    # Crear directorio de datos si no existe
    RUTA_DATOS.mkdir(exist_ok=True)

    print("[INFO] Cargando datos del sistema...")
    catalogo, usuarios, prestamos, reservas, multas = cargar_datos()
    print(f"[OK] Datos cargados: {len(catalogo)} libros, {len(usuarios)} usuarios, {len(prestamos)} préstamos")

    # Loop principal con menú
    while True:
        try:
            mostrar_menu_principal()
            opcion = input("\nSeleccione una opción: ").strip()

            match opcion:
                case "1":
                    menu_gestion_catalogo(catalogo, usuarios, prestamos, reservas, multas)
                case "2":
                    menu_gestion_usuarios(catalogo, usuarios, prestamos, reservas, multas)
                case "3":
                    menu_gestion_prestamos(catalogo, usuarios, prestamos, reservas, multas)
                case "4":
                    menu_gestion_multas(catalogo, usuarios, prestamos, reservas, multas)
                case "5":
                    menu_gestion_reservas(catalogo, usuarios, prestamos, reservas, multas)
                case "6":
                    menu_reportes(catalogo, usuarios, prestamos, reservas, multas)
                case "7":
                    guardar_datos(catalogo, usuarios, prestamos, reservas, multas)
                    crear_backup()
                case "0":
                    print("\n[INFO] Guardando datos antes de salir...")
                    guardar_datos(catalogo, usuarios, prestamos, reservas, multas)
                    print("\nHasta luego!")
                    break
                case _:
                    print("[ERROR] Opción inválida. Intente nuevamente.")

        except KeyboardInterrupt:
            print("\n\n[ADVERTENCIA] Interrupción detectada. Guardando datos...")
            guardar_datos(catalogo, usuarios, prestamos, reservas, multas)
            print("Hasta luego!")
            break
        except Exception as e:
            print(f"\n[ERROR] Error inesperado: {e}")
            print("El sistema continuará ejecutándose.")

if __name__ == "__main__":
    main()