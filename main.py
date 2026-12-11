from pathlib import Path
import sys
import pandas as pd

from Formulas import (
    analizar_ruido,
    calcular_desviacion_estandar,
    calcular_leq,
    calcular_lmax,
    calcular_lmin,
)


def resolver_ruta_csv(archivo_csv):
    """Resuelve la ruta del CSV en el directorio actual o junto al script."""
    ruta = Path(archivo_csv)
    if ruta.is_file():
        return ruta

    ruta_junto_al_script = Path(__file__).resolve().parent / ruta
    if ruta_junto_al_script.is_file():
        return ruta_junto_al_script

    raise FileNotFoundError(
        f"No se encontró el archivo CSV: '{archivo_csv}'. "
        "Verifica el nombre o pasa la ruta como argumento."
    )


def cargar_mediciones_csv(archivo_csv, nombre_columna):
    """Lee un archivo CSV y extrae los valores numéricos válidos de la columna."""
    ruta = resolver_ruta_csv(archivo_csv)
    df = pd.read_csv(ruta)

    # Limpia espacios accidentales en los encabezados
    df.columns = df.columns.str.strip()
    columna_limpia = nombre_columna.strip()

    if columna_limpia not in df.columns:
        disponibles = ", ".join(repr(col) for col in df.columns)
        raise KeyError(
            f"La columna '{columna_limpia}' no existe en '{ruta.name}'. "
            f"Columnas disponibles: {disponibles}"
        )

    serie = df[columna_limpia]
    if serie.dtype == object or pd.api.types.is_string_dtype(serie):
        serie = serie.astype(str).str.strip().str.replace(",", ".", regex=False)

    datos_decibelios = pd.to_numeric(serie, errors="coerce").dropna().tolist()
    if not datos_decibelios:
        raise ValueError(
            f"La columna '{columna_limpia}' no contiene valores numéricos válidos."
        )

    return datos_decibelios


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    # =========================================================================
    # COLOCAR TODOS LOS ARCHIVOS CSV QUE SE QUIEREN ANALIZAR EN ESTA LISTA
    # 1) Si están en la misma carpeta que este script, escribe solo el nombre:
    #    "dia1_bloque1.csv"
    # 2) Si están en otra carpeta, escribe la ruta completa:
    #    r"C:\Users\Usuario\Documentos\dia1_bloque1.csv"
    # 3) Agrega o elimina elementos según los archivos que quieras analizar.
    # =========================================================================
    archivos_csv = [
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia1_bloque1.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia1_bloque2.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia2_bloque1.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia2_bloque2.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia2_bloque3.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia3_bloque1.csv",
        r"C:\Users\HP\Downloads\FORMULAS_EN_PYTHON\mediciones\dia4_bloque1.csv",
    ]

    nombre_columna = "Valor (Decibelios)"  # Cambia si la columna tiene otro nombre.

    # Recorre cada archivo y calcula sus resultados de manera independiente.
    for archivo_csv in archivos_csv:
        try:
            datos_decibelios = cargar_mediciones_csv(archivo_csv, nombre_columna)

            # Llamado a las fórmulas (se mantienen intactas).
            leq = calcular_leq(datos_decibelios)
            lmax = calcular_lmax(datos_decibelios)
            lmin = calcular_lmin(datos_decibelios)
            sigma = calcular_desviacion_estandar(datos_decibelios)

            print(f"\n=== Resultados Individuales: {Path(archivo_csv).name} ===")
            print(f"Promedio Energético (Leq): {leq} dB")
            print(f"Nivel Máximo (Lmax):       {lmax} dB")
            print(f"Nivel Mínimo (Lmin):       {lmin} dB")
            print(f"Desviación Estándar (σ):   {sigma} dB")

            # Resumen general en diccionario
            resumen = analizar_ruido(datos_decibelios)
            print("\n=== Resumen General ===")
            print(resumen)

        except (FileNotFoundError, KeyError, ValueError, pd.errors.EmptyDataError) as error:
            mensaje = error.args[0] if isinstance(error, KeyError) and error.args else error
            print(f"Error al procesar '{archivo_csv}': {mensaje}", file=sys.stderr)
            # Continúa con el siguiente CSV aunque este archivo tenga un problema.


if __name__ == "__main__":
    main()