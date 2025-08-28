import random

def generar_mazo():
    # Genera un mazo de 52 cartas de póker desordenado.
    palos = ['t', 'c', 'd', 'p']  # Tréboles, Corazones, Diamantes, Picas
    valores = list(range(1, 14))
    mazo = []
    for palo in palos:
        for valor in valores:
            mazo.append((valor, palo))  # Tupla (valor, palo)
    random.shuffle(mazo)
    return mazo

def bubble_sort(lista):
    # Ordena una lista de cartas usando Bubble Sort por palo y luego valor.
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j][1] > lista[j+1][1]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
            elif lista[j][1] == lista[j+1][1] and lista[j][0] > lista[j+1][0]:
                lista[j], lista[j+1] = lista[j+1], lista[j]
    return lista

def dividir_por_palo(mazo_ordenado):
    # Divide el mazo ordenado en cuatro listas por palo y convierte a string.
    mazo_t, mazo_c, mazo_d, mazo_p = [], [], [], []
    for valor, palo in mazo_ordenado:
        carta_formateada = f"{valor}{palo}"
        if palo == 't':
            mazo_t.append(carta_formateada)
        elif palo == 'c':
            mazo_c.append(carta_formateada)
        elif palo == 'd':
            mazo_d.append(carta_formateada)
        elif palo == 'p':
            mazo_p.append(carta_formateada)
    return mazo_t, mazo_c, mazo_d, mazo_p

# --- Lógica Principal del Programa ---

# 1. Generar el mazo desordenado
mazo_desordenado = generar_mazo()

# 2. Imprimir el mazo desordenado
print("Mazo Inicial Desordenado:")
print(mazo_desordenado)

# 3. Ordenar el mazo
mazo_ordenado = bubble_sort(mazo_desordenado.copy())

# 4. Dividir el mazo ordenado por palos
mazo_t, mazo_c, mazo_d, mazo_p = dividir_por_palo(mazo_ordenado)

# 5. Unir todos los mazos en una sola línea
mazo_final = mazo_t + mazo_c + mazo_d + mazo_p

# 6. Imprimir el mazo final ordenado
print("\n=== Mazo Final Ordenado ===")
print(mazo_final)
