# ------------------------------------------------------------
# FASE 5 - EVALUACION FINAL POA
# Curso: Fundamentos de Programacion
# Problema 2: Aplicacion de promociones en un menu de restaurante
#
# El programa aplica un descuento del 15 % a los productos que
# pertenecen a una categoria objetivo y cuyo precio base supera
# un umbral establecido.
# ------------------------------------------------------------

# Matriz del menu:
# [Nombre del producto, Categoria, Precio base]
menu = [
    ["Hamburguesa especial", "Platos principales", 28000],
    ["Pizza personal", "Platos principales", 22000],
    ["Ensalada cesar", "Ensaladas", 18000],
    ["Limonada natural", "Bebidas", 8000],
    ["Pasta Alfredo", "Platos principales", 25000],
    ["Brownie con helado", "Postres", 14000],
    ["Filete de pollo", "Platos principales", 32000]
]

# Condiciones de la promocion
CATEGORIA_OBJETIVO = "Platos principales"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(producto, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.

    Aplica un descuento del 15 % cuando el producto pertenece
    a la categoria objetivo y su precio base es mayor al umbral.
    En caso contrario, conserva el precio base.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return round(precio_final, 2)


def mostrar_informe():
    """Recorre el menu y muestra el resultado de la promocion."""
    print("=" * 76)
    print("             RESTAURANTE - INFORME DE PROMOCIONES")
    print("=" * 76)
    print(f"Categoria con promocion : {CATEGORIA_OBJETIVO}")
    print(f"Precio base mayor a     : ${UMBRAL_PRECIO:,.0f} COP")
    print(f"Descuento aplicado      : {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print("-" * 76)
    print(f"{'PRODUCTO':<25} {'PRECIO BASE':>17} {'PRECIO FINAL':>19}")
    print("-" * 76)

    for producto in menu:
        precio_final = calcular_precio_final(
            producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )

        nombre = producto[0]
        precio_base = producto[2]

        print(
            f"{nombre:<25} "
            f"${precio_base:>15,.0f} "
            f"${precio_final:>17,.0f}"
        )

    print("=" * 76)
    print("Proceso finalizado correctamente.")


# Punto de entrada del programa
if __name__ == "__main__":
    mostrar_informe()
