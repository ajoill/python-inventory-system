"""
Script de demostración del Sistema de Gestión de Inventario
Proyecto #1 - Máster en IA Generativa
"""

from inventory import (
    add_product,
    delete_product,
    search_product,
    search_category,
    get_categories,
    update_product
)


def print_separator():
    print("\n" + "=" * 60 + "\n")


def demo_add_products():
    """Demostración: Añadir productos"""
    print("📦 DEMO 1: Añadiendo productos al inventario")
    print_separator()

    # Añadir varios productos
    id1 = add_product("Electrónica", "Laptop HP Pavilion", 799.99)
    print(f"✅ Producto añadido con ID: {id1}")

    id2 = add_product("Electrónica", "Mouse Logitech", 25.50)
    print(f"✅ Producto añadido con ID: {id2}")

    id3 = add_product("Ropa", "Camiseta Nike", 35.00)
    print(f"✅ Producto añadido con ID: {id3}")

    id4 = add_product("Alimentos", "Café Premium", 12.99)
    print(f"✅ Producto añadido con ID: {id4}")

    return [id1, id2, id3, id4]


def demo_search_products():
    """Demostración: Buscar productos"""
    print("🔍 DEMO 2: Buscando productos")
    print_separator()

    # Buscar por nombre
    resultados = search_product("laptop")
    print(f"Búsqueda 'laptop': {len(resultados)} resultado(s)")
    for producto in resultados:
        print(f"  - {producto['name']} | Precio: ${producto['price']:.2f}")

    print()

    # Buscar otro producto
    resultados = search_product("nike")
    print(f"Búsqueda 'nike': {len(resultados)} resultado(s)")
    for producto in resultados:
        print(f"  - {producto['name']} | Categoría: {producto['category']}")


def demo_search_by_category():
    """Demostración: Buscar por categoría"""
    print("📁 DEMO 3: Filtrando por categoría")
    print_separator()

    # Buscar por categoría
    electronicos = search_category("Electrónica")
    print(f"Productos en Electrónica: {len(electronicos)}")
    for producto in electronicos:
        print(f"  - {producto['name']} | ${producto['price']:.2f}")


def demo_get_statistics():
    """Demostración: Obtener estadísticas"""
    print("📊 DEMO 4: Estadísticas del inventario")
    print_separator()

    categorias = get_categories()
    print("Resumen por categorías:")
    for categoria, cantidad in categorias.items():
        print(f"  {categoria}: {cantidad} producto(s)")

    total = sum(categorias.values())
    print(f"\n📦 Total de productos en inventario: {total}")


def demo_update_product(product_id):
    """Demostración: Actualizar producto"""
    print("✏️  DEMO 5: Actualizando productos")
    print_separator()

    print(f"Actualizando producto {product_id}...")

    # Actualizar solo el precio
    success = update_product(product_id, price=699.99)
    if success:
        print(f"✅ Precio actualizado a $699.99")

        # Buscar el producto actualizado
        productos = search_product("laptop")
        if productos:
            print(f"Nuevo precio: ${productos[0]['price']:.2f}")
    else:
        print("❌ No se pudo actualizar el producto")


def demo_delete_product(product_id):
    """Demostración: Eliminar producto"""
    print("🗑️  DEMO 6: Eliminando productos")
    print_separator()

    print(f"Eliminando producto {product_id}...")
    success = delete_product(product_id)

    if success:
        print(f"✅ Producto {product_id} eliminado correctamente")
    else:
        print(f"❌ No se pudo eliminar el producto {product_id}")


def main():
    """Función principal de demostración"""
    print("\n" + "🎓" * 30)
    print("  SISTEMA DE GESTIÓN DE INVENTARIO - DEMO")
    print("  Máster en IA Generativa - Proyecto #1")
    print("🎓" * 30)

    try:
        # 1. Añadir productos
        ids = demo_add_products()

        # 2. Buscar productos
        demo_search_products()

        # 3. Filtrar por categoría
        demo_search_by_category()

        # 4. Estadísticas
        demo_get_statistics()

        # 5. Actualizar producto
        demo_update_product(ids[0])

        # 6. Eliminar producto
        demo_delete_product(ids[3])

        # 7. Estadísticas finales
        print_separator()
        print("📊 ESTADÍSTICAS FINALES")
        print_separator()
        demo_get_statistics()

        print_separator()
        print("✅ ¡Demo completada exitosamente!")
        print("📁 Los datos se han guardado en: data/inventario.json")
        print_separator()

    except Exception as e:
        print(f"\n❌ Error durante la demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()