# E03-L2-01 · Cierre financiero al 9 de diciembre de 2026

**Quién:** Ari Araya (infraestructura y nube).  
**Para:** lámina 2 (infografía) y reunión de cierre.  
**Excel:** `Tablero-KPI-Kiran-cierre-9dic.xlsx` (copia del tablero Eva 2, con los cortes posteriores al 19 oct registrados).  
**Fuentes:** corte informado Eva 2 (19 oct); valores *planificados* del mismo tablero para 9 nov, 4 dic y 9 dic; lámina de Giannina (C-05 a segunda fase, techo US$ 20.700).

Skarlett puede copiar el recuadro “De un vistazo” sin reinterpretar. Los puntajes de contraparte los confirma Giannina (E03-L2-04). Los defectos de noviembre y diciembre los carga Skarlett (E03-L2-03): en este Excel quedan vacíos a propósito.

---

## Supuestos que usa este cierre

Sin E03-EQ-02 y E03-EQ-03 el Excel no se puede llenar. Aquí quedan escritos para que el equipo los ratifique:

1. **Fecha de corte:** 9 de diciembre de 2026 (E03-EQ-01).
2. **Regla de cifras (E03-EQ-02):** el 19 de octubre **no se toca**. En los cortes siguientes, *real = plan*, salvo un desvío que esté documentado. No hay desvío escrito de gasto, así que no se inventa uno.
3. **C-05 (E03-EQ-03):** **diferido** a una segunda fase. No se construyó. Techo aprobado **US$ 20.700**. No se usa contingencia. API de modelo **US$ 0**.

Si el equipo cambia C-05 a aprobado, hay que rehacer este archivo: techo solicitado US$ 21.040 e incremento de caja US$ 200–340.

---

## De un vistazo (lámina 2)

| Dato | Al 9 dic 2026 | Lectura |
|---|---|---|
| Base del plan | **US$ 18.810** | Trabajo planificado, sin contingencia |
| Gasto ejecutado | **US$ 18.810** | 100 % de la base. Igual al plan de cierre |
| Techo aprobado | **US$ 20.700** | No se redimensionó |
| Desviación vs plan | **0 %** | Bajo el umbral del 10 %. No se detiene gasto |
| Contingencia | **US$ 1.890 · sin uso** | 12 % sobre la base; cerrada sin acta |
| Saldo de la base | **US$ 0** | El piloto gastó lo planificado, no el techo |
| Reserva intacta | **US$ 1.890** | Techo − ejecutado |
| API de modelo | **US$ 0 / 120** | Tope existía por si C-05 entraba; no se usó |
| C-05 | **Diferido** | Sin gasto de Gemini ni de nube extra del canal |

**Acción por desviación > 10 %:** no aplica. La regla sigue vigente para operación: si se cruza, se detiene el gasto no comprometido.

---

## Serie que no contradice el 19 de octubre

El gasto *planificado* de cada corte es la base × avance planificado (ya estaba en el Excel Eva 2). El ejecutado nuevo es igual a ese plan.

| Corte | Hito | Avance plan | Gasto plan (US$) | Gasto real (US$) | Desviación |
|---|---|---|---|---|---|
| 19 oct 2026 | Inventario validado | 54,9 % | 10.346 | **10.346** (congelado) | 0 % |
| 9 nov 2026 | Tablero operativo | 78,2 % | 14.672 | 14.672 | 0 % |
| 4 dic 2026 | Tickets, pruebas e informe | 97,7 % | 18.434 | 18.434 | 0 % |
| 9 dic 2026 | Cierre y traspaso | 100 % | 18.810 | **18.810** | 0 % |

Del 19 oct al 9 dic se ejecutaron **US$ 8.464** (el saldo que Eva 2 dejaba sobre la base). No es un salto: es el resto del plan.

---

## Efecto de C-05 en techo y gasto

| Si C-05… | Techo | Caja extra | Este cierre |
|---|---|---|---|
| Aprobado (fase 1) | US$ 21.040 solicitado | US$ 200–340 (API + GCloud + colchón) | **No es el caso** |
| Aprobado con contingencia | US$ 20.700, reserva más chica | 200–340 de los 1.890 | **No es el caso** |
| **Diferido / no construido** | **US$ 20.700** | **US$ 0** | **Este cierre** |

El canal no sustituye al soporte humano. GPU, lago empresarial y modelo propio siguen fuera. No se declara un ahorro en dólares: el acta no midió consultas evitadas porque el canal no operó.

---

## Puesta en marcha vs operación

| Qué | Quién lo paga | Al 9 dic |
|---|---|---|
| Puesta en marcha (este proyecto) | Techo del piloto | US$ 18.810 ejecutados |
| Hosting recurrente después del traspaso | Operación de la empresa social | No es un segundo piloto; dirección lo asume fuera de esta EDT |
| API de asistencia | Solo si C-05 se abre en otra fase | US$ 0 en esta ventana |

---

## Qué no va en la infografía

- El Excel completo.
- Partidas inventadas de hosting mes a mes.
- Techo US$ 21.040 como si estuviera autorizado.
- Hundidos del estudio de terreno (US$ 2.800): siguen **fuera** del techo.
