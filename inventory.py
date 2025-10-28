"""
═══════════════════════════════════════════════════════════════════════════
INVENTORY.PY - SISTEMA DE GESTIÓN DE INVENTARIO
═══════════════════════════════════════════════════════════════════════════

PROPÓSITO:
    Este es el módulo principal del sistema de inventario. Contiene todas las
    funciones que permiten gestionar productos: añadir, eliminar, buscar,
    actualizar y obtener estadísticas.

FUNCIONES PRINCIPALES (API PÚBLICA):
    ├─ add_product(category, name, price)
    ├─ delete_product(product_id)
    ├─ search_product(name)
    ├─ search_category(category)
    ├─ get_categories()
    └─ update_product(product_id, category, name, price)

DEPENDENCIAS:
    - utils.py: Funciones auxiliares (load_json, save_json, validaciones)

ESTRUCTURA DE DATOS:
    Cada producto es un diccionario con:
    {
        "product_id": "prod_0001",    # ID único generado automáticamente
        "category": "Electrónica",    # Categoría del producto
        "name": "Laptop HP",          # Nombre descriptivo
        "price": 799.99               # Precio en formato decimal
    }

FLUJO TÍPICO:
    1. Usuario llama a una función (ej: add_product)
    2. Se validan los datos de entrada
    3. Se carga el inventario actual (load_json)
    4. Se realiza la operación solicitada
    5. Se guarda el inventario actualizado (save_json)
    6. Se retorna el resultado

AUTOR: [Tu nombre]
FECHA: 2025-10-28
═══════════════════════════════════════════════════════════════════════════
"""

# ════════════════════════════════════════════════════════════════════════════
# IMPORTACIONES
# ════════════════════════════════════════════════════════════════════════════
# Importamos solo lo que necesitamos de utils.py para mantener el código limpio

from utils import (
    load_json,  # Función para cargar el inventario desde JSON
    save_json,  # Función para guardar el inventario en JSON
    validate_category,  # Función para validar categorías
    validate_price,  # Función para validar precios
    CATEGORIAS_VALIDAS  # Lista de categorías válidas (constante)
)


# ════════════════════════════════════════════════════════════════════════════
# FUNCIÓN 1: AÑADIR PRODUCTO
# ════════════════════════════════════════════════════════════════════════════

def add_product(category, name, price):
    """
    Añade un nuevo producto al inventario.

    Esta es la función más básica del sistema. Toma los datos de un producto,
    los valida, genera un ID único, crea el producto y lo guarda en el archivo JSON.

    PARÁMETROS:
        category (str): Categoría del producto
                       Debe ser una de: "Electrónica", "Ropa", "Alimentos",
                       "Hogar", "Deportes", "Otros"

        name (str): Nombre descriptivo del producto
                   No puede estar vacío
                   Ejemplos: "Laptop HP Pavilion", "Camiseta Nike"

        price (float | str | int): Precio del producto
                                  Debe ser >= 0
                                  Ejemplos: 799.99, "50", 100

    RETORNA:
        str: ID único del producto creado (formato: "prod_0001")

    EXCEPCIONES:
        ValueError: Si alguna validación falla:
                   - Categoría no válida
                   - Precio negativo o inválido
                   - Nombre vacío

    EJEMPLO DE USO:
        >>> id_producto = add_product("Electrónica", "Laptop HP", 799.99)
        >>> print(id_producto)
        prod_0001

        >>> # Con precio como string
        >>> id_producto = add_product("Ropa", "Camiseta", "25.50")
        >>> print(id_producto)
        prod_0002

        >>> # Error: categoría inválida
        >>> add_product("Juguetes", "Muñeca", 20.0)
        ValueError: Categoría inválida: 'Juguetes'...

    PROCESO INTERNO:
        1. Valida categoría (debe estar en CATEGORIAS_VALIDAS)
        2. Valida y convierte precio a float
        3. Valida que el nombre no esté vacío
        4. Carga el inventario actual
        5. Incrementa el contador de IDs
        6. Genera el nuevo ID (formato: prod_XXXX)
        7. Crea el diccionario del producto
        8. Añade el producto a la lista
        9. Guarda todo en el JSON
        10. Retorna el ID generado

    NOTAS IMPORTANTES:
        - El ID se genera automáticamente, NO lo proporciona el usuario
        - Los IDs son secuenciales: prod_0001, prod_0002, prod_0003...
        - Si se elimina prod_0002, el siguiente será prod_0004 (no reutiliza IDs)
        - La función es "atómica": o se guarda todo o no se guarda nada
    """

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 1: VALIDAR CATEGORÍA
    # ═══════════════════════════════════════════════════════════════════════
    # Verificamos que la categoría sea una de las permitidas

    if not validate_category(category):
        # Si la categoría no es válida, lanzamos un error informativo
        # f-string permite insertar variables en el mensaje
        raise ValueError(
            f"Categoría inválida: '{category}'. "
            f"Categorías válidas: {CATEGORIAS_VALIDAS}"
        )

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 2: VALIDAR Y CONVERTIR PRECIO
    # ═══════════════════════════════════════════════════════════════════════
    # validate_price() hace dos cosas:
    #   1. Convierte a float (si es string o int)
    #   2. Verifica que no sea negativo
    # Si algo falla, validate_price lanzará ValueError

    price = validate_price(price)
    # Ahora price es definitivamente un float válido >= 0

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 3: VALIDAR NOMBRE
    # ═══════════════════════════════════════════════════════════════════════
    # Verificamos que el nombre no esté vacío y sea string

    # isinstance(name, str) verifica que name sea de tipo string
    # not name es True si name está vacío ("") o es None
    if not name or not isinstance(name, str):
        raise ValueError("El nombre del producto no puede estar vacío")

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 4: CARGAR EL INVENTARIO ACTUAL
    # ═══════════════════════════════════════════════════════════════════════
    # Cargamos todos los datos del JSON a memoria

    data = load_json()
    # data ahora contiene:
    # {
    #   "last_id": 5,
    #   "categories": [...],
    #   "products": [...]
    # }

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 5: GENERAR ID ÚNICO
    # ═══════════════════════════════════════════════════════════════════════

    # Incrementar el contador de IDs
    # Si last_id era 5, ahora será 6
    data["last_id"] += 1
    # Esto es equivalente a: data["last_id"] = data["last_id"] + 1

    # Formatear el ID con el prefijo "prod_" y 4 dígitos
    # :04d significa: formato decimal (d) con 4 dígitos, rellenando con ceros
    # Ejemplos:
    #   f"prod_{1:04d}"  → "prod_0001"
    #   f"prod_{42:04d}" → "prod_0042"
    #   f"prod_{999:04d}" → "prod_0999"
    product_id = f"prod_{data['last_id']:04d}"

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 6: CREAR EL DICCIONARIO DEL PRODUCTO
    # ═══════════════════════════════════════════════════════════════════════
    # Creamos un diccionario con toda la información del producto

    nuevo_producto = {
        "product_id": product_id,  # ID único que acabamos de generar
        "category": category,  # Categoría ya validada
        "name": name,  # Nombre ya validado
        "price": price  # Precio ya validado y convertido a float
    }

    # Ejemplo de cómo se ve el diccionario:
    # {
    #   "product_id": "prod_0001",
    #   "category": "Electrónica",
    #   "name": "Laptop HP Pavilion",
    #   "price": 799.99
    # }

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 7: AÑADIR EL PRODUCTO A LA LISTA
    # ═══════════════════════════════════════════════════════════════════════
    # append() añade un elemento al final de una lista

    data["products"].append(nuevo_producto)
    # Ahora data["products"] contiene el nuevo producto al final

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 8: GUARDAR TODOS LOS CAMBIOS EN EL JSON
    # ═══════════════════════════════════════════════════════════════════════
    # save_json() escribe todo el inventario actualizado al archivo

    save_json(data)
    # Ahora los cambios son permanentes en disco

    # ═══════════════════════════════════════════════════════════════════════
    # PASO 9: RETORNAR EL ID DEL PRODUCTO CREADO
    # ═══════════════════════════════════════════════════════════════════════
    # Retornamos el ID para que el usuario sepa qué ID se le asignó

    return product_id


def delete_product(product_id): #eliminamos por id, no por nombre
    #load_json()
    data = load_json()

    # Buscar el producto
    for i, product in enumerate (data["products"]):
        if product["product_id"] == product_id:
            print("Se ha eliminado", data["products"].pop(i)) # Eliminar de la LISTA usando el índice i
            save_json(data)
            return True # indicando que ha sido un exito la eliminación

# indica si llegamos aquí, no se encontró el producto
    return False


def search_product(name):
    """Busca productos por nombre (búsqueda parcial, case-insensitive)"""

    # Cargar inventario
    data = load_json()

    # Lista para resultados
    resultados = []

    # Convertir búsqueda a minúsculas
    name_lower = name.lower()

    # Recorrer productos
    for product in data["products"]:
        # Convertir nombre del producto a minúsculas
        product_name_lower = product["name"].lower()

        # ¿Coincide? (búsqueda parcial)
        if name_lower in product_name_lower:
            # Crear diccionario con datos del producto
            resultado = {
                "product_id": product["product_id"],
                "category": product["category"],
                "name": product["name"],
                "price": product["price"]
            }

            # Añadir a resultados
            resultados.append(resultado)

    # Retornar lista (vacía si no hay coincidencias)
    return resultados


def search_category(category):
    """
    Obtiene todos los productos de una categoría específica

    Parámetros:
        category (str): Categoría a buscar (ejemplo: "Electrónica")

    Retorna:
        list: Lista de diccionarios con productos de esa categoría
    """

    # Cargar inventario
    data = load_json()

    # Lista para resultados
    resultados = []

    # Recorrer productos
    for product in data["products"]:

        # ¿Este producto es de la categoría buscada?
        if product["category"] == category:  # ✅ Filtrar por categoría

            # Crear diccionario con datos del producto
            resultado = {
                "product_id": product["product_id"],
                "category": product["category"],
                "name": product["name"],
                "price": product["price"]
            }

            # Añadir a resultados
            resultados.append(resultado)

    # Retornar lista (vacía si no hay productos en esa categoría)
    return resultados


def get_categories():
    """Devuelve un resumen de categorías con número de productos"""

    # PASO 1: Cargar inventario
    data = load_json()

    # PASO 2: Inicializar diccionario con todas las categorías en 0
    contador_dic = {categoria: 0 for categoria in CATEGORIAS_VALIDAS}
    # Resultado: {"Electrónica": 0, "Ropa": 0, "Alimentos": 0, ...}

    # PASO 3: Recorrer PRODUCTOS
    for product in data["products"]:
        # Obtener la categoría de este producto
        categoria = product["category"]

        # Incrementar el contador de esa categoría
        contador_dic[categoria] += 1

    # PASO 4: Retornar el diccionario con el conteo
    return contador_dic


def update_product(product_id, category=None, name=None, price=None):
    """Actualiza un producto (solo los campos proporcionados)"""

    # Validar parámetros opcionales (solo si NO son None)
    if category is not None and not validate_category(category):
        raise ValueError(
            f"Categoría inválida: '{category}'. "
            f"Categorías válidas: {CATEGORIAS_VALIDAS}"
        )

    if price is not None:
        price = validate_price(price)

    if name is not None and (not name or not isinstance(name, str)):
        raise ValueError("El nombre del producto no puede estar vacío")

    # Cargar inventario
    data = load_json()

    # Buscar el producto
    for product in data["products"]:
        if product["product_id"] == product_id:

            # Actualizar solo los campos proporcionados
            if category is not None:
                product["category"] = category

            if name is not None:
                product["name"] = name

            if price is not None:
                product["price"] = price

            # Guardar cambios (DENTRO del if)
            save_json(data)

            # Retornar True (actualización exitosa)
            return True

    # Si llegamos aquí, no se encontró el producto
    return False

