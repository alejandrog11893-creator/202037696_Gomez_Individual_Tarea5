"""Lecturas críticas de corriente en subestación (Escenario 1).

Indexa en un conjunto las lecturas de corriente de una subestación
eléctrica para consultar en O(1) si un valor existe y alertar cuando
supera el umbral de sobrecorriente. Integrado al sistema en la Tarea 5
a partir de la versión ya optimizada bajo PEP 8 en la Tarea 4
(Lenguajes Interpretados, UNAD, 202037696).
"""

LIMITE_SOBRECORRIENTE_A = 25.0

HISTORIAL_CORRIENTE_A = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
LECTURAS_UNICAS = frozenset(HISTORIAL_CORRIENTE_A)


def existe_valor_critico(valor, lecturas=LECTURAS_UNICAS):
    """Busca el valor en O(1) y alerta si excede el umbral."""
    existe = valor in lecturas
    if existe and valor > LIMITE_SOBRECORRIENTE_A:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA "
            "EN LA SUBESTACIÓN: EL VALOR SUPERA "
            "LOS LÍMITES"
        )
    return existe


def main():
    """Ejecuta una consulta de demostración sobre el historial simulado."""
    for valor in (12.8, 30.2):
        encontrado = existe_valor_critico(valor)
        print(f"Valor {valor} A -> encontrado: {encontrado}")


if __name__ == "__main__":
    main()
