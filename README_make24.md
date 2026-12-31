# Make 24

Juego de cálculo mental: combina todas las fichas con +, −, × y ÷ para conseguir 24 u otro objetivo.

## Modos

| Modo | En qué consiste | Puntos |
|---|---|---|
| **Campaña Clásica 24** (principal) | Objetivo 24, con niveles y un reto sorpresa de 20 s | Sí |
| Academia Guiada 24 | 8 lecciones paso a paso | Sí |
| Expresión Directa 24 | Escribir la fórmula completa | Sí |
| Objetivo Variable | La meta cambia en cada ronda | Sí |
| MAKE ??? | 6 fichas (1-99) para acercarse a una meta de 1 a 999 | Sí |
| Crear Mano Propia | Elegir 4 números del 1 al 9 y la meta | No |

Reintentar una mano sirve para practicar, pero no vuelve a puntuar.

## Ayudas para aprender

- Al pedir la solución se explica la estrategia.
- **Para repasar** (dentro de Crear Mano Propia) guarda las manos en las que se pidió pista o solución, o se agotó el tiempo. MAKE ??? no se incluye.

## Teclado

| Tecla | Acción |
|---|---|
| 1-9 | Elegir la ficha con ese número |
| A-G | Elegir una ficha con letra (resultados o números de dos cifras) |
| + − * / | Operación |
| Retroceso | Deshacer |
| H / S / N | Pista / Solución / Nueva mano (N no funciona en la Academia) |
| Esc | Cerrar la ventana abierta |
| Tab y Enter | Moverse por los botones y pulsarlos |

## Cómo ejecutarlo

```bash
pip install streamlit
streamlit run make24_app.py
```

Se necesita conexión a internet para cargar las fuentes.

## Datos del jugador

El nombre y el progreso se guardan codificados en la dirección (URL) de la página. **Quien comparta ese enlace comparte también esos datos**, así que conviene usar un apodo.
