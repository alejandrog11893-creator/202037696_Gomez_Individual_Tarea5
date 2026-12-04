"""Control de flujo en destiladora de bioetanol (Escenario 4).

Módulo de control: ajusta la apertura/cierre de la electroválvula de
una destiladora de bioetanol según el caudal leído por un flujómetro
electromagnético, y descarta el lote ante turbulencia sostenida.
Integrado al sistema en la Tarea 5 a partir del desarrollo de la
Tarea 2 (Lenguajes Interpretados, UNAD, 202037696).
"""

CAUDAL_INICIAL_L_MIN = 10.0
CAUDAL_MINIMO_L_MIN = 12.0
CAUDAL_MAXIMO_L_MIN = 18.0
LIMITE_TURBULENCIA_L_MIN = 25.0
UMBRAL_SOSTENIDO = 3
LIMITE_ITERACIONES = 50


def simular_control_caudal(caudal_inicial=CAUDAL_INICIAL_L_MIN):
    """Simula el lazo de control de caudal y retorna el historial.

    Reproduce la lógica corregida de la Tarea 2: una lectura aislada
    por encima de 25 L/min no descarta el lote; solo se descarta tras
    tres lecturas consecutivas (turbulencia sostenida).
    """
    caudal = caudal_inicial
    lecturas_criticas = 0
    historial = []

    for ciclo in range(LIMITE_ITERACIONES):
        if caudal > LIMITE_TURBULENCIA_L_MIN:
            lecturas_criticas += 1
            if lecturas_criticas >= UMBRAL_SOSTENIDO:
                mensaje = (
                    f"VALIDACIÓN: Lote descartado por turbulencia "
                    f"sostenida en el ciclo {ciclo}"
                )
                historial.append(mensaje)
                break
            continue
        lecturas_criticas = 0

        if caudal < CAUDAL_MINIMO_L_MIN:
            mensaje = (
                f"Ciclo {ciclo}: Abriendo electroválvula de entrada "
                f"(caudal={caudal:.2f} L/min)"
            )
            caudal += 1.5
        elif CAUDAL_MINIMO_L_MIN <= caudal <= CAUDAL_MAXIMO_L_MIN:
            mensaje = (
                f"Ciclo {ciclo}: Caudal en zona óptima "
                f"(caudal={caudal:.2f} L/min)"
            )
            caudal += 0.1
        else:
            mensaje = (
                f"Ciclo {ciclo}: Cerrando compuerta por exceso de flujo "
                f"(caudal={caudal:.2f} L/min)"
            )
            caudal -= 2.0
        historial.append(mensaje)

    return historial


def main():
    """Punto de entrada: ejecuta la simulación y la imprime en consola."""
    for linea in simular_control_caudal():
        print(linea)


if __name__ == "__main__":
    main()
