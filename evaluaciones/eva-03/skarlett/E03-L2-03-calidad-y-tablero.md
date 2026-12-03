# E03-L2-03 · Cifras de calidad y sincronización del tablero

**Quién:** Skarlett Tropan (calidad e impacto).  
**Para:** lámina 2 y reunión de cierre.  
**Corte:** 9 de diciembre de 2026.  
**Fuentes:** tablero de Eva 2 (corte registrado del 19 oct); regla de Ari en `E03-L2-01` (real = plan salvo desvío escrito); lámina 3 de Giannina (hitos en fecha, C-05 a segunda fase).  
**Excel de Ari:** `Tablero-KPI-Kiran-cierre-9dic.xlsx` en su rama. Las celdas de defectos de noviembre y diciembre las dejó vacías a propósito. Esta ficha dice con qué se llenan.

No se inventa una densidad nueva. La regla de calidad del propio plan es: si no hay medición, la celda queda **«sin base»** y no se pinta de rojo.

---

## Qué queda congelado el 19 de octubre

Único corte con real medido en el tablero de Eva 2.

| Indicador | Meta | Real al 19 oct 2026 | Semáforo | Decisión |
| --- | --- | --- | --- | --- |
| Densidad de defectos | ≤ 5 por cada 1.000 líneas, y 0 bloqueantes | **3**, menores y ya corregidos; **0** bloqueantes | Verde | Seguir con las pruebas del sprint |
| Aceptación del hito | ≥ 4 / 5 | **4 / 5** | Verde | Cerrar el corte. Es el mínimo: no hay margen |
| Avance | Igual al plan (atraso ≤ 3 días con causa) | **54,9 %** | Verde | Continuar |
| Gasto | Desviación ≤ 10 % | **US$ 10.346**, desviación **0 %** | Verde | Continuar; contingencia sin uso |

Esos cuatro números no se reescriben.

---

## Noviembre y diciembre: qué se carga y qué no

| Corte | Hito | Defectos | Bloqueantes | Aceptación | Semáforo de calidad |
| --- | --- | --- | --- | --- | --- |
| 9 nov 2026 | Tablero operativo | **Sin base nueva** | Sin bloqueante abierto documentado | Puntaje: lo confirma Giannina (E03-L2-04). La fecha está en su lámina como cumplida | Verde. «Sin base» no es alerta |
| 4 dic 2026 | Tickets, pruebas e informe | **Sin base nueva** | Igual | Igual | Verde |
| 9 dic 2026 | Cierre y traspaso | **Sin base nueva** | **0** abiertos al cierre | Igual | Verde |

Por qué no se copia el 3 hacia adelante: ese 3 es una medición del 19 de octubre, no una proyección. Por qué no se pone el 5 del plan: el 5 es el **techo** del indicador, no un conteo de defectos. Publicar “5” sería inventar que la calidad empeoró hasta el límite.

Lectura para la infografía, en una frase: **último real medido, 3 por cada 1.000 líneas el 19 de octubre; umbral ≤ 5; cero bloqueantes; sin desvío posterior escrito.**

Reapertura de desarrollo (meta bajo 20 %): no hay una tasa publicada en Eva 2. No se calcula una. No se mezcla con tickets que se reabran ya en terreno: eso va a la bitácora de soporte.

---

## Trello y Excel, el mismo corte

Captura de Trello al **19 de octubre** (lámina 2 de Eva 2): Backlog 8, Comprometido del sprint 2: 5, En curso 6, Bloqueado 0, En revisión 0, Listo 13, Cambios 5.

| Hecho | Trello al 19 oct | Excel al 19 oct | ¿Se contradicen? |
| --- | --- | --- | --- |
| Bloqueos | Bloqueado **0** | Bloqueantes **0** | No |
| Corte de inventario | El sprint sigue (hay trabajo en curso: es el arranque del tablero, no el fin del piloto) | Hito aceptado **4 / 5**, avance **54,9 %** | No. Miden cosas distintas del mismo día |
| Cambios | Lista Cambios: **5** tarjetas | El registro formal es el que autoriza construir | No se lee la lista de Trello como si ya estuvieran construidos |

No hay en el repositorio un export de Trello al 9 de diciembre. Eso lo deja Nicolás (E03-PRE-05). Hasta que exista, **no se publica un porcentaje de sprint al cierre**. La meta sigue siendo ≥ 80 % de lo comprometido. El límite de trabajo en curso sigue en 2 por persona.

El Excel financiero de Ari (gasto 10.346 → 14.672 → 18.434 → 18.810, desviación 0 %) no habla de defectos. Esta ficha no lo reinterpreta.

---

## Semáforos que la lámina 2 puede usar

| Lectura | Semáforo | Por qué |
| --- | --- | --- |
| Hitos en su fecha, del 19 oct al 9 dic | Verde | Lo dice la lámina de Giannina. El único puntaje escrito es 4 / 5 el 19 oct |
| Gasto US$ 18.810, desviación 0 %, techo US$ 20.700 | Verde | Ari. Bajo el umbral del 10 % |
| Calidad | Verde | Último real dentro del umbral; lo posterior es «sin base», no rojo |
| C-05 | No es un semáforo de falla | Diferido. No se construyó. No se informa como hecho |

---

## Qué no va en la infografía

- Un “3 defectos” fechado en noviembre o en diciembre.
- Un “5 defectos” porque esa es la meta.
- Un porcentaje de sprint al 9 de diciembre.
- Conteos de hogares, energía o subsidio.
