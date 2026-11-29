import random
import time

NUM_TRANSACCIONES = 300


def obtener_datos_iniciales(modo="aleatorios", n=NUM_TRANSACCIONES):
    """Genera n transacciones en orden aleatorio, ascendente o descendente."""
    transacciones = []
    for _ in range(n):
        milisegundos = random.randrange(24 * 60 * 60 * 1000)
        horas, resto = divmod(milisegundos, 60 * 60 * 1000)
        minutos, resto = divmod(resto, 60 * 1000)
        segundos, ms = divmod(resto, 1000)
        transacciones.append({
            "timestamp": f"{horas:02}:{minutos:02}:{segundos:02}.{ms:03}",
            "simbolo": "AAPL",
            "precio": round(random.uniform(100, 250), 2),
        })

    if modo in ("ordenados", "inversos"):
        merge_sort(transacciones)
        if modo == "inversos":
            transacciones.reverse()
    elif modo != "aleatorios":
        raise ValueError("Modo de generación desconocido.")
    return transacciones


def seleccionar_modo_generacion():
    print("\nForma de generar los datos:")
    print("1. Completamente aleatorios")
    print("2. Ordenados por tiempo")
    print("3. En orden inverso")
    opciones = {"1": "aleatorios", "2": "ordenados", "3": "inversos"}
    while True:
        opcion = input("Seleccione una opción (1-3): ").strip()
        if opcion in opciones:
            return opciones[opcion]
        print("Opción no válida.")


def mostrar_transacciones(transacciones):
    if not transacciones:
        print("\nEl arreglo está vacío.")
        return
    print("\n" + "=" * 50)
    print(f"{'#':<4} | {'Timestamp':<14} | {'Símbolo':<8} | {'Precio ($)':<10}")
    print("-" * 50)
    for idx, t in enumerate(transacciones, start=1):
        print(f"{idx:<4} | {t['timestamp']:<14} | {t['simbolo']:<8} | {t['precio']:>10.2f}")
    print("=" * 50)
    print(f"Total de registros: {len(transacciones)}")


def ingresar_transaccion(transacciones):
    print("\n--- Ingresar Nueva Transacción ---")
    timestamp = input("Ingrese el timestamp (formato HH:MM:SS.mmm): ").strip()
    if not timestamp:
        print("El timestamp no puede estar vacío.")
        return
    simbolo = input("Ingrese el símbolo de la acción (AAPL): ").strip().upper() or "AAPL"
    try:
        precio = float(input("Ingrese el precio de la acción: ").strip())
    except ValueError:
        print("[!] Precio no válido. Debe ser un número.")
        return
    transacciones.append({"timestamp": timestamp, "simbolo": simbolo, "precio": precio})
    print(f"Transacción registrada con éxito: {timestamp} | {simbolo} | ${precio:.2f}")


def bubble_sort_optimizado(transacciones):
    comparaciones = intercambios = 0
    for fin in range(len(transacciones) - 1, 0, -1):
        hubo_intercambio = False
        for i in range(fin):
            comparaciones += 1
            if transacciones[i]["timestamp"] > transacciones[i + 1]["timestamp"]:
                transacciones[i], transacciones[i + 1] = transacciones[i + 1], transacciones[i]
                intercambios += 1
                hubo_intercambio = True
        if not hubo_intercambio:
            break
    return transacciones, comparaciones, intercambios


def selection_sort(transacciones):
    intercambios = 0
    n = len(transacciones)
    for i in range(n - 1):
        minimo = i
        for j in range(i + 1, n):
            if transacciones[j]["timestamp"] < transacciones[minimo]["timestamp"]:
                minimo = j
        if minimo != i:
            transacciones[i], transacciones[minimo] = transacciones[minimo], transacciones[i]
            intercambios += 1
    # Se hace exactamente una comparación por cada par de índices i < j.
    return transacciones, n * (n - 1) // 2, intercambios


def insertion_sort(transacciones):
    comparaciones = intercambios = 0
    for i in range(1, len(transacciones)):
        j = i
        timestamp = transacciones[i]["timestamp"]
        while j > 0:
            comparaciones += 1
            if transacciones[j - 1]["timestamp"] <= timestamp:
                break
            transacciones[j - 1], transacciones[j] = transacciones[j], transacciones[j - 1]
            intercambios += 1
            j -= 1
    return transacciones, comparaciones, intercambios


def merge_sort(transacciones):
    auxiliar = [None] * len(transacciones)
    comparaciones = movimientos = 0

    def ordenar(inicio, fin):
        nonlocal comparaciones, movimientos
        if fin - inicio < 2:
            return
        medio = (inicio + fin) // 2
        ordenar(inicio, medio)
        ordenar(medio, fin)
        izquierda, derecha, destino = inicio, medio, inicio
        # Mezcla las dos mitades. En un empate toma primero de la izquierda.
        while izquierda < medio and derecha < fin:
            comparaciones += 1
            if transacciones[izquierda]["timestamp"] <= transacciones[derecha]["timestamp"]:
                auxiliar[destino] = transacciones[izquierda]
                izquierda += 1
            else:
                auxiliar[destino] = transacciones[derecha]
                derecha += 1
            destino += 1
        for indice in range(izquierda, medio):
            auxiliar[destino] = transacciones[indice]
            destino += 1
        for indice in range(derecha, fin):
            auxiliar[destino] = transacciones[indice]
            destino += 1
        for indice in range(inicio, fin):
            transacciones[indice] = auxiliar[indice]
        # Cada elemento se escribe al auxiliar y luego al arreglo principal.
        movimientos += 2 * (fin - inicio)

    ordenar(0, len(transacciones))
    return transacciones, comparaciones, movimientos


def quick_sort(transacciones):
    comparaciones = intercambios = 0

    def particionar(inicio, fin):
        nonlocal comparaciones, intercambios
        pivote = transacciones[fin]["timestamp"]
        posicion = inicio
        # Lomuto compara cada elemento del tramo con el último, una vez.
        comparaciones += fin - inicio
        for indice in range(inicio, fin):
            if transacciones[indice]["timestamp"] <= pivote:
                if indice != posicion:
                    transacciones[posicion], transacciones[indice] = transacciones[indice], transacciones[posicion]
                    intercambios += 1
                posicion += 1
        # Solo cuentan los swaps entre posiciones distintas.
        if posicion != fin:
            transacciones[posicion], transacciones[fin] = transacciones[fin], transacciones[posicion]
            intercambios += 1
        return posicion

    def ordenar(inicio, fin):
        if inicio < fin:
            pivote = particionar(inicio, fin)
            ordenar(inicio, pivote - 1)
            ordenar(pivote + 1, fin)

    ordenar(0, len(transacciones) - 1)
    return transacciones, comparaciones, intercambios


def heap_sort(transacciones):
    comparaciones = intercambios = 0

    def hundir(raiz, limite):
        nonlocal comparaciones, intercambios
        while 2 * raiz + 1 < limite:
            mayor = 2 * raiz + 1
            derecho = mayor + 1
            # Compara únicamente timestamps de nodos existentes.
            if derecho < limite:
                comparaciones += 1
                if transacciones[derecho]["timestamp"] > transacciones[mayor]["timestamp"]:
                    mayor = derecho
            comparaciones += 1
            if transacciones[raiz]["timestamp"] >= transacciones[mayor]["timestamp"]:
                break
            transacciones[raiz], transacciones[mayor] = transacciones[mayor], transacciones[raiz]
            intercambios += 1
            raiz = mayor

    # Construye un montículo máximo y extrae sus máximos con swaps reales.
    n = len(transacciones)
    for raiz in range(n // 2 - 1, -1, -1):
        hundir(raiz, n)
    for fin in range(n - 1, 0, -1):
        transacciones[0], transacciones[fin] = transacciones[fin], transacciones[0]
        intercambios += 1
        hundir(0, fin)
    return transacciones, comparaciones, intercambios


ALGORITMOS = {
    "Bubble Sort optimizado": bubble_sort_optimizado,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}
NOTA_MERGE = "Merge Sort cuenta copias al auxiliar y escrituras de regreso."
DESBORDAMIENTO = "Desbordamiento (RecursionError)"


def medir_ordenamiento(transacciones, algoritmo):
    inicio = time.perf_counter()
    _, comparaciones, intercambios = algoritmo(transacciones)
    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return comparaciones, intercambios, tiempo_ms


def ordenar_y_mostrar_tiempo(transacciones, algoritmo):
    # Protege la lista del menú si Quick Sort agota la pila a mitad de la operación.
    copia = transacciones.copy() if algoritmo is quick_sort else transacciones
    try:
        comparaciones, intercambios, tiempo_ms = medir_ordenamiento(copia, algoritmo)
    except RecursionError:
        print(f"{DESBORDAMIENTO}. El último pivote puede producir particiones desbalanceadas.")
        return None
    if copia is not transacciones:
        transacciones[:] = copia
    print(f"Tiempo de ordenamiento: {tiempo_ms:.6f} ms")
    print(f"Comparaciones de timestamps: {comparaciones}")
    print(f"Intercambios: {intercambios}")
    if algoritmo is merge_sort:
        print(NOTA_MERGE)
    return tiempo_ms


def mostrar_comparativa(transacciones):
    print("\nTabla comparativa de ordenamiento")
    print(f"{'Método':<25} | {'Comparaciones':>14} | {'Intercambios':>13} | {'Tiempo (ms)':>12}")
    print("-" * 73)
    for nombre, algoritmo in ALGORITMOS.items():
        try:
            comparaciones, intercambios, tiempo_ms = medir_ordenamiento(transacciones.copy(), algoritmo)
        except RecursionError:
            print(f"{nombre:<25} | {DESBORDAMIENTO}")
            continue
        print(f"{nombre:<25} | {comparaciones:>14} | {intercambios:>13} | {tiempo_ms:>12.6f}")
    print(NOTA_MERGE)



def esta_ordenado(transacciones):
    return all(transacciones[i]["timestamp"] <= transacciones[i + 1]["timestamp"]
               for i in range(len(transacciones) - 1))


def busqueda_binaria(transacciones, timestamp_objetivo):
    inicio_tiempo = time.perf_counter()
    izquierda, derecha, pasos = 0, len(transacciones) - 1, 0
    encontrado = None
    while izquierda <= derecha:
        pasos += 1
        medio = (izquierda + derecha) // 2
        actual = transacciones[medio]["timestamp"]
        if actual == timestamp_objetivo:
            encontrado = transacciones[medio]
            break
        if actual < timestamp_objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return encontrado, pasos, time.perf_counter() - inicio_tiempo


def ejecutar_busqueda(transacciones):
    if not transacciones:
        print("\nArreglo vacío.")
        return
    if not esta_ordenado(transacciones):
        print("\nEl arreglo no está ordenado. La búsqueda binaria requiere orden cronológico.")
        if input("¿Desea ordenarlo ahora con Bubble Sort? (s/n): ").strip().lower() == "s":
            ordenar_y_mostrar_tiempo(transacciones, bubble_sort_optimizado)
        else:
            print("Operación cancelada. Ordene el arreglo primero.")
            return
    timestamp = input("\nIngrese el timestamp exacto a buscar (ej. 14:25:30.145): ").strip()
    resultado, pasos, tiempo = busqueda_binaria(transacciones, timestamp)
    print("\n" + "-" * 45)
    print("RESULTADO DE BÚSQUEDA")
    if resultado:
        print(f"Timestamp    : {resultado['timestamp']}")
        print(f"Símbolo      : {resultado['simbolo']}")
        print(f"Precio       : ${resultado['precio']:.2f}")
    else:
        print(f"Timestamp '{timestamp}' no encontrado")
    print(f"Pasos dados  : {pasos}")
    print(f"Tiempo total : {tiempo * 1e9:.2f} ns ({tiempo * 1e3:.5f} ms)")
    print("-" * 45)


def menu_principal():
    modo = seleccionar_modo_generacion()
    transacciones = obtener_datos_iniciales(modo)
    print(f"Se generaron {len(transacciones)} transacciones ({modo}).")
    while True:
        print("\n    SISTEMA DE TRADING")
        print("1. Mostrar transacciones")
        print("2. Ingresar nueva transacción")
        print("3. Ordenar transacciones")
        print("4. Buscar precio por timestamp exacto (Búsqueda Binaria)")
        print("5. Comparar métricas de ordenamiento")
        print("6. Generar nuevos datos")
        print("7. Salir")
        opcion = input("Seleccione una opción (1-7): ").strip()
        if opcion == "1":
            mostrar_transacciones(transacciones)
        elif opcion == "2":
            ingresar_transaccion(transacciones)
        elif opcion == "3":
            algoritmos = {str(i): (nombre, funcion)
                          for i, (nombre, funcion) in enumerate(ALGORITMOS.items(), start=1)}
            print("\nMétodos de ordenamiento")
            for numero, (nombre, _) in algoritmos.items():
                print(f"{numero}. {nombre}")
            metodo = input(f"Seleccione un método (1-{len(algoritmos)}): ").strip()
            if metodo in algoritmos:
                _, algoritmo = algoritmos[metodo]
                if ordenar_y_mostrar_tiempo(transacciones, algoritmo) is not None:
                    print("Arreglo ordenado correctamente.")
                    mostrar_transacciones(transacciones)
            else:
                print("Método no válido.")
        elif opcion == "4":
            ejecutar_busqueda(transacciones)
        elif opcion == "5":
            mostrar_comparativa(transacciones)
        elif opcion == "6":
            modo = seleccionar_modo_generacion()
            transacciones = obtener_datos_iniciales(modo)
            print(f"Se generaron {len(transacciones)} transacciones ({modo}).")
        elif opcion == "7":
            print("\nSaliendo del sistema...")
            break
        else:
            print("Opción no válida. Por favor, ingrese un número del 1 al 7.")


if __name__ == "__main__":
    menu_principal()
