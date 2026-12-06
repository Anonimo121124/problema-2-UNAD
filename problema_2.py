# Problema 2 - Restaurante: promoción en el menú

# Datos de la promoción (definidos previamente)
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000
DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final de un producto.
    Aplica 15 % de descuento si la categoría es la objetivo
    y el precio base es mayor al umbral."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base - (precio_base * DESCUENTO)
    else:
        return precio_base


# Matriz del menú: [nombre, categoría, precio base]
menu = [
    ["Bandeja paisa", "Platos fuertes", 28000],
    ["Sopa de mondongo", "Sopas", 18000],
    ["Churrasco", "Platos fuertes", 35000],
    ["Arroz con pollo", "Platos fuertes", 15000],
    ["Limonada", "Bebidas", 6000],
    ["pastel de chocolate", "Postres", 22000],
]

# Informe
print("MENÚ CON PROMOCIÓN")
print(f"Categoría objetivo: {CATEGORIA_OBJETIVO} | Umbral: ${UMBRAL:,.0f}")
print("-" * 60)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"{nombre:<20} | Base: ${precio_base:>8,.0f} | Final: ${precio_final:>8,.0f}")