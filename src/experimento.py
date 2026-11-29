import argparse
import csv
import sys
from pathlib import Path

from main import (
    ALGORITMOS, DESBORDAMIENTO, NOTA_MERGE, esta_ordenado,
    medir_ordenamiento, merge_sort, obtener_datos_iniciales, quick_sort,
)

RUTA_CSV = Path(__file__).resolve().parents[1] / "docs" / "resultados_experimento.csv"
TAMANOS = (1000, 10000, 50000)
CASOS = ("Aleatorio", "Ordenado", "Inverso")
COLUMNAS = ("Algoritmo", "Caso", "n", "Comparaciones", "Intercambios", "Tiempo (ms)", "Estado")
FORMATO = "{:<25} | {:<10} | {:>6} | {:>14} | {:>13} | {:>12} | {}"


def ejecutar_experimento(tamanos, ruta_csv):
    if 50000 in tamanos:
        print("Aviso: Bubble Sort, Selection Sort e Insertion Sort con n=50,000 "
              "pueden tardar varios minutos.", flush=True)
    print(NOTA_MERGE)
    print(FORMATO.format(*COLUMNAS), flush=True)
    ruta_csv.parent.mkdir(parents=True, exist_ok=True)
    ruta_temporal = ruta_csv.with_suffix(".tmp")
    limite_anterior = sys.getrecursionlimit()
    sys.setrecursionlimit(3000)
    try:
        with ruta_temporal.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(COLUMNAS)
            for n in tamanos:
                aleatorio = obtener_datos_iniciales(n=n)
                ordenado, _, _ = merge_sort(aleatorio.copy())
                for caso, datos in zip(CASOS, (aleatorio, ordenado, ordenado[::-1])):
                    for nombre, algoritmo in ALGORITMOS.items():
                        copia = datos.copy()
                        try:
                            comparaciones, intercambios, tiempo = medir_ordenamiento(copia, algoritmo)
                        except RecursionError:
                            if algoritmo is not quick_sort:
                                raise
                            fila = (nombre, caso, n, "", "", "", DESBORDAMIENTO)
                            print("  Quick Sort usa el último elemento como pivote. Con claves "
                                  "distintas en orden ascendente o inverso, las particiones "
                                  "tienen tamaños 0 y n-1 y la profundidad es O(n).", flush=True)
                        else:
                            if not esta_ordenado(copia):
                                raise RuntimeError(f"{nombre} falló para {caso}, n={n}")
                            fila = (nombre, caso, n, comparaciones, intercambios,
                                    f"{tiempo:.6f}", "OK")
                        escritor.writerow(fila)
                        print(FORMATO.format(*fila), flush=True)
        ruta_temporal.replace(ruta_csv)
    finally:
        sys.setrecursionlimit(limite_anterior)
        ruta_temporal.unlink(missing_ok=True)
    print(f"CSV guardado en {ruta_csv}")


def principal():
    parser = argparse.ArgumentParser(description="Compara seis algoritmos de ordenamiento.")
    parser.add_argument("--tamanos", type=int, nargs="+", choices=TAMANOS, default=TAMANOS)
    parser.add_argument("--salida", type=Path, default=RUTA_CSV)
    argumentos = parser.parse_args()
    ejecutar_experimento(tuple(dict.fromkeys(argumentos.tamanos)), argumentos.salida)


if __name__ == "__main__":
    principal()
