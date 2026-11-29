import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from experimento import CASOS, RUTA_CSV, TAMANOS
from main import ALGORITMOS

RUTA_GRAFICA = RUTA_CSV.with_name("grafica_tiempo_vs_n.png")


def generar_grafica(ruta_csv, ruta_grafica):
    with ruta_csv.open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))

    figura, ejes = plt.subplots(1, 3, figsize=(13, 4.8), sharey=True)
    leyenda = {}
    for eje, caso in zip(ejes, CASOS):
        filas_caso = [fila for fila in filas if fila["Caso"] == caso]
        tamanos = [n for n in TAMANOS if any(int(fila["n"]) == n for fila in filas_caso)]
        for color, nombre in enumerate(ALGORITMOS):
            datos = {int(fila["n"]): float(fila["Tiempo (ms)"])
                     for fila in filas_caso if fila["Algoritmo"] == nombre and fila["Estado"] == "OK"}
            if datos:
                tiempos = [datos.get(n, float("nan")) for n in tamanos]
                linea, = eje.plot(tamanos, tiempos, marker="o", color=f"C{color}", label=nombre)
                leyenda[nombre] = linea
        eje.set_title(caso)
        eje.set_xlabel("Transacciones (n)")
        eje.set_xscale("log")
        eje.set_yscale("symlog", linthresh=1)
        eje.set_xticks(tamanos, labels=[str(n) for n in tamanos])
        eje.grid(True, alpha=0.25)
    ejes[0].set_ylabel("Tiempo (ms, escala simétrica logarítmica)")
    figura.suptitle("Tiempo de ordenamiento por tamaño y caso")
    figura.legend([leyenda[nombre] for nombre in ALGORITMOS if nombre in leyenda],
                  [nombre for nombre in ALGORITMOS if nombre in leyenda],
                  loc="lower center", ncol=3, frameon=False)
    figura.tight_layout(rect=(0, 0.13, 1, 1))
    ruta_grafica.parent.mkdir(parents=True, exist_ok=True)
    figura.savefig(ruta_grafica, dpi=200)
    plt.close(figura)
    print(f"Gráfica guardada en {ruta_grafica}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Grafica los tiempos del experimento.")
    parser.add_argument("--csv", type=Path, default=RUTA_CSV)
    parser.add_argument("--salida", type=Path, default=RUTA_GRAFICA)
    argumentos = parser.parse_args()
    generar_grafica(argumentos.csv, argumentos.salida)
