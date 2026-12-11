from pathlib import Path
import pandas as pd

ruta_base = Path(__file__).resolve().parent
ruta_csv = ruta_base / "data" / "ventas.csv"

# Cargar la informacion de ventas
datos = pd.read_csv(ruta_csv)

# Mostrar los primeros registros
print(datos.head())

# Mostrar el tamaño de la informacion
print("Cantidad de registros:", len(datos))

# Mostrar las columnas
print("Columnas:", datos.columns.tolist())

# Calcular ingresos
datos["ingresos"] = (
    datos["cantidad"] * datos["precio_unitario"]
)

# Calcular ganancias
datos["ganancias"] = (
    datos["cantidad"] *
    (datos["precio_unitario"] - datos["costo_unitario"])
)

print("\nRESULTADOS DEL NEGOCIO")
print("Ingresos totales:", datos["ingresos"].sum())
print("Ganancias totales:", datos["ganancias"].sum())

# 1. Ingresos por producto
ventas_producto = datos.groupby("producto")["ingresos"].sum()

print("\nINGRESOS POR PRODUCTO")
print(ventas_producto.sort_values(ascending=False))

# 2. Ganancias por ciudad
ganancias_ciudad = datos.groupby("ciudad")["ganancias"].sum()

print("\nGANANCIAS POR CIUDAD")
print(ganancias_ciudad.sort_values(ascending=False))

# 3. Ventas por categoría
ventas_categoria = datos.groupby("categoria")["ingresos"].sum()

print("\nINGRESOS POR CATEGORIA")
print(ventas_categoria.sort_values(ascending=False))

# 4. Promedio de ingresos por pedido
promedio = datos["ingresos"].mean()

print("\nPROMEDIO DE INGRESOS POR REGISTRO:")
print(round(promedio, 2))

import matplotlib.pyplot as plt

# Grafica de ingresos por producto
ventas_producto = datos.groupby("producto")["ingresos"].sum()

ventas_producto.plot(
    kind="bar",
    title="Ingresos por producto",
    xlabel="Producto",
    ylabel="Ingresos"
)

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("ingresos_por_producto.png")
plt.show()
