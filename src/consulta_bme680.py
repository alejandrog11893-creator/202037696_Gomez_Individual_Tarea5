"""Consulta segura del mapa de registros del sensor BME680 (Escenario 1).

Traduce el mapa de registros I2C del sensor BME680 a un diccionario
anidado y permite consultarlo por dirección hexadecimal o por nombre,
sin lanzar KeyError ante una clave inexistente. Integrado al sistema
en la Tarea 5 a partir del desarrollo de la Tarea 3 (Lenguajes
Interpretados, UNAD, 202037696).
"""

import unicodedata

MAX_INTENTOS = 5

# Diccionario anidado corregido: una clave unívoca por registro.
MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}

# Índice de nombres -> dirección, para consultar por nombre de registro.
NOMBRES_REGISTROS = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62",
}


def normalizar(texto):
    """Devuelve el texto en minúsculas, sin tildes y sin espacios extra."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def resolver_direccion(entrada):
    """Convierte la entrada (hex o nombre) en una clave del mapa, o None."""
    entrada = normalizar(entrada)
    if entrada in NOMBRES_REGISTROS:
        return NOMBRES_REGISTROS[entrada]
    try:
        return "0x{:02x}".format(int(entrada, 16))
    except ValueError:
        return None


def mostrar_registro(direccion, datos):
    """Imprime status, calib_val y limit de un registro consultado."""
    print(f"\n--- Registro {direccion} ---")
    estado = "ACTIVO" if datos.get("status") else "INACTIVO"
    print(" status    :", estado)
    print(" calib_val :", datos.get("calib_val"))
    print(" limit     :", datos.get("limit"))


def main():
    """Ejecuta el ciclo de consulta interactiva, limitado por intentos."""
    print("=== Consulta de registros BME680 (I2C) ===")
    print("Registros:", ", ".join(MAPA_BME680))

    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input(
            f"\n[{intento}/{MAX_INTENTOS}] Dirección hex o nombre "
            f"(salir = terminar): "
        )
        if normalizar(entrada) == "salir":
            break

        direccion = resolver_direccion(entrada)
        datos = MAPA_BME680.get(direccion)
        if datos is None:
            print(
                f"Error controlado: '{entrada.strip()}' no existe en el "
                f"mapa."
            )
        else:
            mostrar_registro(direccion, datos)
    else:
        print(f"\nLímite de {MAX_INTENTOS} consultas alcanzado.")

    print("Fin del programa.")


if __name__ == "__main__":
    main()
