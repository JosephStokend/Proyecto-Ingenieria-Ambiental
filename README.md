# Análisis de ruido ambiental

Aplicación en Python con interfaz gráfica que automatiza el cálculo de indicadores de contaminación auditiva a partir de archivos CSV con mediciones en decibelios.

## Indicadores calculados

| Indicador | Descripción |
| --- | --- |
| **Leq** | Nivel sonoro continuo equivalente (promedio energético) |
| **Lmax** | Nivel máximo registrado |
| **Lmin** | Nivel mínimo registrado |
| **σ** | Desviación estándar de las mediciones |

Cada archivo CSV se analiza por separado y los resultados se muestran en una tabla junto con el total de mediciones válidas.

## Archivos del proyecto

- `main3.py`: interfaz gráfica (tkinter) y lectura de los archivos CSV.
- `Formulas.py`: funciones que realizan los cálculos. Debe estar en la misma carpeta que `main3.py`.

## Cómo usarlo

### Opción 1: ejecutable (sin instalar Python)

1. Descomprima el archivo `.zip` que le compartiremos mediante un enlace o carpeta comparitda.
2. Extrae la carpeta completa y abre `AnalisisRuido.exe`.

> Solo funciona en Windows. Si aparece el aviso "Windows protegió su PC", elige **Más información** y luego **Ejecutar de todos modos**.

### Opción 2: desde el código

Requisitos: Python 3 y la librería pandas.

```
pip install pandas
python main3.py
```

## Uso de la aplicación

1. Pulsa **Seleccionar archivos CSV** y elige uno o varios archivos.
2. Verifica que el nombre de la columna sea el correcto (por defecto: `Valor (Decibelios)`).
3. Pulsa **Analizar archivos** para ver los resultados.

Los valores no numéricos de la columna se descartan, y las comas decimales se convierten en puntos.

## Nota

Este es un proyecto académico. Las mediciones se tomaron con una aplicación que simula la medición del sonido, por lo que los valores tienen un margen de error y son referenciales.
