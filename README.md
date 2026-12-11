# Sales Analytics

Primer proyecto de práctica en **Analítica de Datos** con Python, enfocado en la exploración de datos de ventas de productos tecnológicos, cálculo de métricas de negocio y visualización de resultados.

## Estructura del proyecto

```text
sales-analytics/
├── data/
│   └── ventas.csv
├── images/
│   └── ingresos_por_producto.png
├── notebooks/
├── sql/
├── analisis.py
├── primer_programa.py
├── requirements.txt
└── README.md
```

## Qué analiza `analisis.py`

* Carga y exploración inicial del dataset `data/ventas.csv` (registros y columnas).
* Cálculo de **ingresos** y **ganancias** por registro y totales del negocio.
* Agrupaciones y métricas clave:
  * **Ingresos por producto** (ordenados de mayor a menor).
  * **Ganancias por ciudad**.
  * **Ingresos por categoría**.
  * **Promedio de ingresos por registro/pedido**.
* Generación y guardado de gráfico de barras de ingresos por producto en `images/ingresos_por_producto.png`.

## Instalación y ejecución

1. Crea y activa un entorno virtual:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta el script de análisis:
   ```bash
   python analisis.py
   ```