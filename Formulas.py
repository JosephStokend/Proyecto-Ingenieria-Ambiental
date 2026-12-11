import math


def _validar_mediciones(mediciones):
    """
    Valida y convierte las mediciones a una lista de floats finitos.
    """
    if mediciones is None:
        raise ValueError("La lista de mediciones no puede estar vacía.")

    datos = []
    for valor in mediciones:
        if isinstance(valor, bool):
            raise ValueError(f"Medición no numérica encontrada: {valor!r}")
        try:
            numero = float(valor)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Medición no numérica encontrada: {valor!r}") from exc

        if not math.isfinite(numero):
            raise ValueError(f"Medición inválida (NaN o infinito): {valor!r}")
        datos.append(numero)

    if not datos:
        raise ValueError("La lista de mediciones no puede estar vacía.")

    return datos


def calcular_leq(mediciones):
    """
    Calcula el Nivel Sonoro Continuo Equivalente (Promedio Energético Leq).
    Fórmula: Leq = 10 * log10((1/n) * sum(10^(Li / 10)))
    """
    datos = _validar_mediciones(mediciones)
    n = len(datos)
    suma_energia = sum(10 ** (li / 10) for li in datos)
    leq = 10 * math.log10(suma_energia / n)
    return round(leq, 2)


def calcular_lmax(mediciones):
    """Calcula el Nivel Máximo de Ruido (Lmax)."""
    datos = _validar_mediciones(mediciones)
    return max(datos)


def calcular_lmin(mediciones):
    """
    Calcula el Nivel Mínimo de Ruido (Lmin).
    """
    datos = _validar_mediciones(mediciones)
    return min(datos)


def calcular_desviacion_estandar(mediciones):
    """
    Calcula la Desviación Estándar poblacional del ruido (sigma).
    Fórmula: sqrt(sum((Li - L_promedio)^2) / n)
    """
    datos = _validar_mediciones(mediciones)
    n = len(datos)
    promedio_simple = sum(datos) / n
    varianza = sum((li - promedio_simple) ** 2 for li in datos) / n
    sigma = math.sqrt(varianza)
    return round(sigma, 2)


def analizar_ruido(mediciones):
    """
    Función auxiliar que ejecuta todas las métricas juntas y devuelve un diccionario.
    """
    datos = _validar_mediciones(mediciones)
    return {
        "Leq": calcular_leq(datos),
        "Lmax": calcular_lmax(datos),
        "Lmin": calcular_lmin(datos),
        "Desviacion_Estandar": calcular_desviacion_estandar(datos),
        "Total_Mediciones": len(datos),
    }
