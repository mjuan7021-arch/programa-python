# R1: Matriz con datos de sesiones
# Formato:
# [ID Cliente, Duración en segundos, Número de clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 80, 1]
]


# R2: Función para calcular el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    # R3: Clasificación Alta
    if duracion > 180 and clics > 8:
        return "Alto"

    # R4: Clasificación Baja
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # R5: Clasificación Media
    else:
        return "Medio"


# R6: Generar informe final
print("===== INFORME DE COMPROMISO =====\n")

for sesion in sesiones:

    # Guardar datos de cada fila
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamar la función
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar resultado
    print("Cliente:", id_cliente)
    print("Duración:", duracion, "segundos")
    print("Clics:", clics)
    print("Clasificación:", clasificacion)
    print("---------------------------")