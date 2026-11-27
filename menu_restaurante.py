# Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
# Problema 2: Menú de restaurante con promoción
# Autor: Santiago Duran Jimenez

# ---------------------------------------------------------------
# DATOS INICIALES
# ---------------------------------------------------------------
# Parámetros de la promoción (se definen una sola vez, aquí arriba)
CATEGORIA_OBJETIVO = "Bebidas"   # solo esta categoría puede tener descuento
UMBRAL_PRECIO = 8000             # el precio base debe ser MAYOR que este valor
DESCUENTO = 0.15                 # 15 %

# Matriz del menú: cada fila es [Nombre del producto, Categoría, Precio base]
menu = [
    ["Limonada de coco",       "Bebidas",        9500],
    ["Jugo de mango",          "Bebidas",        6500],
    ["Malteada de vainilla",   "Bebidas",       11000],
    ["Bandeja paisa",          "Platos fuertes", 28000],
    ["Pechuga a la plancha",   "Platos fuertes", 24000],
    ["Brownie con helado",     "Postres",        12000],
    ["Tres leches",            "Postres",         9000],
]


# ---------------------------------------------------------------
# FUNCIÓN: calcula el precio final de UN producto
# ---------------------------------------------------------------
def calcular_precio_final(producto, categoria_objetivo, umbral):
    """Recibe una fila del menú y devuelve su precio final."""
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Las DOS condiciones deben cumplirse al mismo tiempo (and)
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)   # aplica 15 % de descuento
    else:
        return precio_base                     # se mantiene el precio base


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
print("MENÚ DEL RESTAURANTE - PROMOCIÓN")
print(f"Descuento del {int(DESCUENTO * 100)} % en '{CATEGORIA_OBJETIVO}' "
      f"con precio base mayor a ${UMBRAL_PRECIO:,}")
print("-" * 60)

for producto in menu:                          # ciclo: una vuelta por producto
    nombre = producto[0]
    precio_base = producto[2]
    precio_final = calcular_precio_final(producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

    print(f"Producto:      {nombre}")
    print(f"Precio base:   ${precio_base:,.0f}")
    print(f"Precio final:  ${precio_final:,.0f}")
    print("-" * 60)
