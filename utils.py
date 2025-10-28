"""
═══════════════════════════════════════════════════════════════════════════
UTILS.PY - FUNCIONES AUXILIARES DEL INVENTARIO
═══════════════════════════════════════════════════════════════════════════

PROPÓSITO:
    Este módulo contiene todas las funciones auxiliares que dan soporte al
    sistema de inventario. Se encarga de:
    - Inicializar y gestionar el archivo JSON
    - Cargar y guardar datos de forma segura
    - Validar datos de entrada (categorías, precios)

ESTRUCTURA:
    1. Configuración global (constantes)
    2. Funciones de inicialización
    3. Funciones de carga y guardado
    4. Funciones de validación

DEPENDENCIAS:
    - json: Para trabajar con archivos JSON
    - os: Para operaciones con archivos y directorios

AUTOR: [Tu nombre]
FECHA: 2025-10-28
═══════════════════════════════════════════════════════════════════════════
"""

import json  # Módulo estándar de Python para trabajar con formato JSON
import os  # Módulo estándar de Python para operaciones del sistema operativo

# ════════════════════════════════════════════════════════════════════════════
# SECCIÓN 1: CONFIGURACIÓN GLOBAL
# ════════════════════════════════════════════════════════════════════════════
# Estas constantes se usan en todo el proyecto. Al definirlas aquí en un solo
# lugar, si necesitamos cambiarlas después, solo lo hacemos una vez.

# Nombre de la carpeta donde se guardarán todos los datos
# Usamos una carpeta separada para mantener el código organizado
DATA_DIR = "data"

# Ruta completa al archivo JSON donde se guardará el inventario
# os.path.join() construye la ruta de forma correcta según el sistema operativo
# En Windows: "data\inventario.json"
# En Linux/Mac: "data/inventario.json"
JSON_FILE = os.path.join(DATA_DIR, "inventario.json")

# Lista de categorías válidas para clasificar productos
# "Otros" es la categoría comodín para productos que no encajan en las demás
# Si quieres añadir más categorías, simplemente agrégalas a esta lista
CATEGORIAS_VALIDAS = [
    "Electrónica",  # Laptops, teléfonos, tablets, etc.
    "Ropa",  # Camisetas, pantalones, zapatos, etc.
    "Alimentos",  # Comida, bebidas, snacks, etc.
    "Hogar",  # Muebles, decoración, electrodomésticos, etc.
    "Deportes",  # Equipamiento deportivo, ropa deportiva, etc.
    "Otros"  # Cualquier producto que no encaje en las categorías anteriores
]


# ============================================================================
# FUNCIONES DE INICIALIZACIÓN
# ============================================================================

def inicializar_inventario():
    """
    Crea el archivo JSON inicial si no existe
    Esta función se ejecuta automáticamente al cargar datos
    """
    # Paso 1: Crear la carpeta 'data/' si no existe
    # os.path.exists verifica si la ruta existe
    if not os.path.exists(DATA_DIR):
        # os.makedirs crea la carpeta (y carpetas padres si es necesario)
        os.makedirs(DATA_DIR)

    # Paso 2: Crear el archivo JSON si no existe
    if not os.path.exists(JSON_FILE):
        # Estructura inicial del inventario vacío
        datos_iniciales = {
            "last_id": 0,  # Contador para generar IDs únicos
            "categories": CATEGORIAS_VALIDAS,  # Lista de categorías válidas
            "products": []  # Lista vacía de productos
        }

        # Abrir archivo en modo escritura ('w') con codificación UTF-8
        # 'with' asegura que el archivo se cierre automáticamente
        with open(JSON_FILE, 'w', encoding='utf-8') as file:
            # json.dump convierte el diccionario a JSON y lo escribe en el archivo
            # indent=2 hace el JSON legible (con indentación)
            # ensure_ascii=False permite caracteres especiales (acentos, ñ, etc.)
            json.dump(datos_iniciales, file, indent=2, ensure_ascii=False)

        # Mensaje informativo
        print(f"✓ Inventario inicializado en: {JSON_FILE}")


# ============================================================================
# FUNCIONES DE CARGA Y GUARDADO
# ============================================================================

def load_json():
    """
    Carga el inventario desde el archivo JSON

    Returns:
        dict: Datos del inventario con la estructura:
              {
                  "last_id": int,
                  "categories": list,
                  "products": list
              }
    """
    # Asegurar que el archivo existe antes de intentar leerlo
    inicializar_inventario()

    try:
        # Abrir archivo en modo lectura ('r')
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            # json.load lee el archivo y lo convierte de JSON a diccionario Python
            return json.load(file)

    except json.JSONDecodeError:
        # Si el archivo JSON está corrupto o mal formateado
        print("⚠ Error: JSON corrupto. Reiniciando inventario...")

        # Eliminar el archivo corrupto
        os.remove(JSON_FILE)

        # Crear uno nuevo desde cero
        inicializar_inventario()

        # Intentar cargar de nuevo
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)


def save_json(data):
    """
    Guarda el inventario en el archivo JSON
    Sobrescribe completamente el contenido anterior

    Args:
        data (dict): Datos del inventario a guardar
    """
    # Abrir archivo en modo escritura (sobrescribe el contenido)
    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        # Convertir el diccionario Python a JSON y guardarlo
        json.dump(data, file, indent=2, ensure_ascii=False)


# ============================================================================
# FUNCIONES DE VALIDACIÓN
# ============================================================================

def validate_category(category):
    """
    Valida que una categoría sea válida

    Args:
        category (str): Categoría a validar

    Returns:
        bool: True si la categoría está en CATEGORIAS_VALIDAS, False si no

    Ejemplo:
        validate_category("Electrónica")  # → True
        validate_category("Juguetes")     # → False
    """
    # Verifica si la categoría está en la lista de categorías válidas
    # 'in' busca el elemento en la lista
    return category in CATEGORIAS_VALIDAS


def validate_price(price):
    """
    Valida y convierte el precio a float
    Verifica que el precio sea un número válido y no negativo

    Args:
        price: Precio a validar (puede ser str, int o float)
               Ejemplos: 99.99, "99.99", 100

    Returns:
        float: Precio validado y convertido a float

    Raises:
        ValueError: Si el precio no es válido o es negativo

    Ejemplos:
        validate_price(99.99)    # → 99.99
        validate_price("50")     # → 50.0
        validate_price(-10)      # → ValueError
        validate_price("abc")    # → ValueError
    """
    try:
        # Intentar convertir el precio a float
        # float() puede convertir: "99.99" → 99.99, 100 → 100.0
        price_float = float(price)

        # Verificar que no sea negativo
        if price_float < 0:
            raise ValueError("El precio no puede ser negativo")

        # Si todo está bien, retornar el precio como float
        return price_float

    except (ValueError, TypeError):
        # ValueError: si no se puede convertir a float (ej: "abc")
        # TypeError: si price es None o un tipo incompatible
        raise ValueError(f"Precio inválido: {price}")