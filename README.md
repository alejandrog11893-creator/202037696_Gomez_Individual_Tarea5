# 202037696_Gomez_Individual_Tarea5

Repositorio individual de integración para la **Tarea 5 — Proyecto en
GitHub y Artículo de Sustentación**, curso Lenguajes Interpretados
(código 202037696), Universidad Nacional Abierta y a Distancia (UNAD).

**Autor:** Alejandro Gómez Granada — 1037624021 — Grupo 202037696_17
**Docente:** Luis Fernando Salas Núñez

## Descripción

Este repositorio consolida, en una única arquitectura de software
versionada y normalizada bajo el estándar PEP 8, los tres módulos
desarrollados individualmente a lo largo del periodo:

| Módulo | Origen | Escenario |
|---|---|---|
| `src/control_caudal_destiladora.py` | Tarea 2 | Escenario 4 — Control de flujo en destiladora de bioetanol (flujómetro electromagnético) |
| `src/consulta_bme680.py` | Tarea 3 | Escenario 1 — Mapeo del registro I2C del sensor de calidad de aire BME680 a diccionarios anidados |
| `src/consulta_sobrecorriente.py` | Tarea 4 | Escenario 1 — Consulta de corriente crítica en subestación eléctrica, optimizada de O(N) a O(1) |

## Normalización aplicada en la integración (Fase II)

Durante la consolidación se auditaron los tres módulos como un solo
sistema y se homogeneizaron bajo las mismas reglas:

- 4 espacios de indentación, `snake_case` en variables y funciones,
  constantes en `UPPER_SNAKE_CASE`, ninguna línea mayor a 79 caracteres
  (verificado con `pycodestyle`, 0 incidencias).
- Encapsulamiento uniforme: los tres módulos exponen ahora una función
  `main()` protegida por `if __name__ == "__main__":`, convención que
  en el desarrollo original solo seguía el módulo de la Tarea 3.
- Docstring de módulo homogéneo (una línea de título + descripción +
  trazabilidad a la tarea de origen) en los tres archivos.

Verificación de estilo:

```bash
python3 -m pycodestyle --max-line-length=79 src/*.py
```

## Ejecución

Cada módulo puede ejecutarse de forma independiente (no requiere
dependencias externas, solo la biblioteca estándar de Python 3):

```bash
python3 src/control_caudal_destiladora.py
python3 src/consulta_sobrecorriente.py
python3 src/consulta_bme680.py   # interactivo
```

## Documento de sustentación

El Artículo de Sustentación Técnica y las evidencias de la actividad se
entregan en el documento Word correspondiente
(`202037696_Gomez_Tarea5.docx`), fuera de este repositorio.

## Referencias

- Van Rossum, G., Warsaw, B., & Coghlan, A. (2001). *PEP 8 — Style guide
  for Python code*. Python Software Foundation.
  https://peps.python.org/pep-0008/
- Universidad Nacional Abierta y a Distancia. (2026). *Guía de
  aprendizaje — Tarea 5 - Proyecto en GitHub y Artículo de
  Sustentación*. Curso Lenguajes Interpretados (202037696).
