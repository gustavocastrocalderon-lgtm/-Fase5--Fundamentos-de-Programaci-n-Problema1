# PROBLEMA 1: FASE 5
# GUSTAVO YUNIOR CASTRO CALDERON 
# Grupo 213022_24
# INGENIERIA DE TELECOMUNICACIONES
# Código Fuente: autoría propia

# ============================================
# Problema 1 - Clasificación de Compromiso
# ============================================

# Matriz con datos de sesiones
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 10],
    ["C005", 80, 1]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    # Nivel Alto
    if duracion > 180 and clics > 8:
        return "Alto"

    # Nivel Bajo
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # Nivel Medio
    else:
        return "Medio"


# Generación del informe
print("===================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("===================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente} --> Compromiso: {clasificacion}")