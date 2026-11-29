# Equipo4_PI_AnalisisAlgoritmos

## Integrantes

| Nombre completo                   | Matrícula |
| :-------------------------------- | :-------- |
| Abraham Giovanni Barrera Torres   | S23017343 |
| José Fernando Enríquez Maldonado  | S23021811 |
| Pedro Alonso Montes Fabian        | S23017378 |
| Erick Yamil Rodriguez Castellanos | S23017379 |
| Josue Eliel Rosaldo Santiago      | S23017357 |

## Descripción del proyecto

Este proyecto consiste en un sistema de trading simulado desarrollado en Python, cuyo objetivo es implementar y comparar seis algoritmos de ordenamiento: **Bubble Sort optimizado**, **Selection Sort**, **Insertion Sort**, **Merge Sort**, **Quick Sort** y **Heap Sort**.

El sistema permite generar y administrar transacciones, ordenarlas por _timestamp_ y buscar una transacción específica mediante **búsqueda binaria**. También muestra métricas de rendimiento, como el número de comparaciones, intercambios y tiempo de ejecución.

Además, incluye un experimento para comparar el comportamiento de los seis algoritmos con tres tamaños de entrada (`1,000`, `10,000` y `50,000` transacciones) y tres escenarios: **datos aleatorios**, **ordenados** e **inversos**. Los resultados permiten contrastar el rendimiento observado con la complejidad teórica de cada algoritmo.

## Estructura del repositorio

```text
EquipoX_PI_AnalisisAlgoritmos/
│
├── src/
│   ├── main.py
│   ├── experimento.py
│   ├── generar_grafica.py
│
├── docs/
│   ├── reporte.pdf
│   ├── resultados_experimento.csv
│   └── grafica_tiempo_vs_n.png
│
└── README.md
```

**Descripción de las carpetas:**

- `src/`: contiene el código fuente del sistema, los algoritmos de ordenamiento, la búsqueda binaria y los scripts del experimento.
- `docs/`: contiene el reporte final en PDF, los resultados experimentales en CSV y la gráfica de rendimiento.
- `README.md`: presenta la descripción del proyecto y las instrucciones para ejecutarlo.

## Requisitos

- Python 3.x.
- Biblioteca `matplotlib`, necesaria únicamente para generar la gráfica.

Para instalar la dependencia, ejecuta:

```bash
python -m pip install matplotlib
```

## Instrucciones de ejecución

Clona el repositorio y abre una terminal en la carpeta principal del proyecto.

### 1. Ejecutar el menú interactivo

Entra a la carpeta `src/` y ejecuta:

```bash
cd src
python main.py
```

Desde el menú puedes generar transacciones, mostrarlas, ingresar nuevas transacciones, ordenarlas, buscar un precio mediante búsqueda binaria y consultar las métricas de los algoritmos.

### 2. Ejecutar el experimento de complejidad

Desde la carpeta `src/`, ejecuta:

```bash
python experimento.py
```

El programa realiza las pruebas con los seis algoritmos, utilizando los tres tamaños de entrada y los tres escenarios. Al finalizar, guarda los resultados en:

```text
docs/resultados_experimento.csv
```

> **Nota:** La ejecución completa puede tardar considerablemente, especialmente con `50,000` transacciones, debido al costo de los algoritmos de complejidad cuadrática.

Para realizar una prueba más rápida, puedes indicar los tamaños que deseas evaluar:

```bash
python experimento.py --tamanos 1000 10000
```

### 3. Generar la gráfica

Una vez generado el archivo CSV, ejecuta:

```bash
python generar_grafica.py
```

El script utiliza los resultados del experimento para generar una gráfica comparativa del tiempo de ejecución de los algoritmos según el tamaño y el tipo de entrada.

## Consideraciones

Quick Sort utiliza el particionamiento de Lomuto y selecciona el último elemento como pivote. Por este motivo, con entradas ordenadas, inversas o con claves iguales puede generar particiones desequilibradas y alcanzar el límite de recursión. Cuando esto ocurre, el programa registra el resultado como `RecursionError`.

## Reporte

El reporte final se encuentra en `docs/reporte.pdf`. Incluye la clasificación de los seis algoritmos, el análisis de Merge Sort mediante el Método Maestro, la explicación del peor caso de Quick Sort, los resultados experimentales, la gráfica comparativa, las evidencias de ejecución y las conclusiones del proyecto.
