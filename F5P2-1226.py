#Nombre estudiante: Andrés Felipe Samboní Muñoz
#Grupo: 875
#Programa: Ingeniería de Sistemas
#Código Fuente: F5P2-1126

# ---------- R2: Parámetros de la promoción ----------
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000
DESCUENTO = 0.15

# ---------- R1: Matriz del menú [nombre, categoría, precio base] ----------
menu = [
    ["Hamburguesa",    "Platos fuertes", 25000],
    ["Pizza",          "Platos fuertes", 18000],
    ["Lasaña",         "Platos fuertes", 32000],
    ["Ensalada César", "Entradas",       14000],
    ["Sopa del día",   "Entradas",        9000],
    ["Limonada",       "Bebidas",         6000],
    ["Brownie",        "Postres",        12000],
]

# ---------- R3: Función que calcula el precio final ----------
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base * (1 - DESCUENTO)   # aplica el descuento
    return precio_base                          # mantiene el precio base

# ---------- Encabezado de la salida ----------
print(f"{'Producto':<16}{'Precio base':>14}{'Precio final':>16}")
print("-" * 46)

# ---------- Inicializar índice i = 0 ----------
i = 0

# ---------- R4: Ciclo mientras i < cantidad de productos ----------
while i < len(menu):

    # Obtener producto actual: nombre, categoría y precio base
    nombre = menu[i][0]
    categoria = menu[i][1]
    precio_base = menu[i][2]

    # R3: Evaluar la promoción y calcular el precio final
    precio_final = calcular_precio_final(categoria, precio_base)

    # R5: Mostrar nombre, precio base y precio final
    print(f"{nombre:<16}{'$' + format(precio_base, ',.0f'):>14}{'$' + format(precio_final, ',.0f'):>16}")

    # Incrementar índice i = i + 1
    i = i + 1