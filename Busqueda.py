import heapq

# Grafo con tiempo (minutos) y precio (pesos)
grafo = {
    "Portal Americas": {
        "Banderas": {"tiempo": 5, "precio": 2000},
        "Kennedy": {"tiempo": 9, "precio": 3000}
    },
    "Banderas": {
        "Kennedy": {"tiempo": 4, "precio": 1500}
    },
    "Kennedy": {
        "Avenida Boyaca": {"tiempo": 6, "precio": 2500},
        "Calle 26": {"tiempo": 10, "precio": 3500}
    },
    "Avenida Boyaca": {
        "Calle 26": {"tiempo": 7, "precio": 2000}
    },
    "Calle 26": {
        "Centro": {"tiempo": 3, "precio": 1000}
    },
    "Centro": {
        "Calle 72": {"tiempo": 5, "precio": 2000}
    },
    "Calle 72": {}
}

# Función para encontrar las 3 mejores rutas
def tres_mejores_rutas(grafo, inicio, destino):
    cola = [(0, 0, inicio, [])]  
    # (tiempo_total, precio_total, nodo_actual, camino)

    rutas = []

    while cola:
        tiempo, precio, nodo, camino = heapq.heappop(cola)

        # Construimos el camino
        camino = camino + [nodo]

        # Si llegamos al destino
        if nodo == destino:
            rutas.append((camino, tiempo, precio))

            if len(rutas) == 3:
                return rutas
            continue

        # Expandimos vecinos
        for vecino, datos in grafo[nodo].items():
            nuevo_tiempo = tiempo + datos["tiempo"]
            nuevo_precio = precio + datos["precio"]

            heapq.heappush(
                cola,
                (nuevo_tiempo, nuevo_precio, vecino, camino)
            )

    return rutas


# Ejecutar el algoritmo
rutas = tres_mejores_rutas(grafo, "Portal Americas", "Calle 72")

# Mostrar resultados
for i, (ruta, tiempo, precio) in enumerate(rutas, 1):
    print(f"\nRuta {i}:")
    print(" → ".join(ruta))
    print("Tiempo total:", tiempo, "minutos")
    print("Costo total:", precio, "pesos")