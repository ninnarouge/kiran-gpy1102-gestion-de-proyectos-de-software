# E03-DEF-04 · Respuestas a las cuatro preguntas — Skarlett Tropan

**Quién:** Skarlett Tropan (calidad e impacto).  
**Reunión:** cierre del piloto Kiran, 9 de diciembre de 2026.  
**Sostén:** lámina 1 (nodos 5 y 7), lámina 2 (`laminas/index.html`), `E03-L1-03`, `E03-L2-03`, `E03-L3-05`.  
**No leer** la lámina ni este archivo. Idea central → desarrollo → ejemplo. El docente puede preguntar cualquiera de las cuatro.

Giannina abre. Tú muestras la infografía y las lecciones. También tienes que poder hablar de integración y de tu aporte, no solo de defectos.

La retrospectiva que citas en la pregunta 2 es un **borrador**. Si el equipo cambia una nota antes del ensayo, cambias esa respuesta y dejas el resto.

---

## 1. ¿Cómo se integra Kiran en la organización y cómo se relaciona con sus otros flujos?

**Idea central.** Kiran no instala paneles. Deja visible el kit, la falla y el informe, y el 9 de diciembre eso pasa de proyecto a operación.

La empresa social ya tenía tres flujos: el técnico en terreno, la decisión de dirección y la rendición a quien financia. Kiran los une. El técnico registra el estado (activo, en falla o de baja), por lote si no hay señal. Eso entra al inventario. El tablero muestra qué está caído. El ticket nace de esa falla y se asigna al soporte local. El informe a donantes sale de esa misma operación. Los hogares no usan la aplicación: el efecto en ellos es indirecto.

En el mapa hay dos nodos que sostengo yo. El **5, impacto y reportes**: un informe exportable, sin la base de hogares. El **7, capacitación y traspaso**: guía breve, taller con el soporte, y la empresa social queda a cargo. La línea del **9 de diciembre** es la frontera. A la derecha, el técnico atiende tickets todos los días: eso ya no es este proyecto.

La base técnica (cuenta 6) no es mía, pero la uso: roles de acceso, datos mínimos y ambiente de piloto distinto del de pruebas. El donante recibe el reporte, no la base.

**Ejemplo (lámina 1).** Un kit pasa a falla. El técnico lo carga. El tablero lo muestra. Nace el ticket. La prueba en terreno confirma que el informe no está contando un kit fantasma. Si el kit se da de baja, deja de contar como activo. Dirección ve el tablero. El patrocinador ve el informe del 4 de diciembre, no la lista de hogares.

**Si piden más.** El técnico local no está a tiempo completo y está en la ruta crítica: sin su carga, el reporte no se puede creer. C-05 no está en este flujo. Quedó diferido. El soporte sigue siendo humano. PMBOK 6.ª dirige el proyecto hasta el traspaso. El ticket cotidiano, después, es operación.

---

## 2. ¿Cuáles son las lecciones aprendidas y las áreas de mejora del equipo?

**Idea central.** Supimos no construir lo que no estaba autorizado y no reescribir el 19 de octubre. Lo que hay que mejorar es cerrar las tres herramientas el mismo día, y no dejar la calidad para el final.

- **Fortaleza.** El cambio se evaluó antes de construirse. La foto en el ticket se rechazó porque empujaba el informe del 4 de diciembre. C-05 no se hizo sin techo. API en US$ 0. Contingencia de US$ 1.890 sin uso.
- **Fortaleza.** Una sola fuente. El Excel del 19 de octubre sigue diciendo 54,9 %, US$ 10.346, 4 de 5 y 3 defectos por cada 1.000 líneas.
- **Debilidad.** Dirección y tablero cayeron en la misma persona en la misma fase. Giannina lo dice en su recuadro: en el próximo proyecto esas horas se separan en la línea base.
- **Debilidad.** La calidad tiene un solo real medido. Noviembre y diciembre no tienen densidad nueva. Completar el gasto con el plan es válido. Inventar defectos, no.
- **Procedimiento.** Antes del review, Project Libre, Trello y Excel tienen que decir lo mismo. Si no hay medición, la celda dice «sin base» ese día y no se pinta de rojo. El tope de nube y la carga por rol van en la solicitud de cambio, antes de aceptar el trabajo.

**Cierre.** Mi recuadro: no inventé una densidad para noviembre ni diciembre. En el próximo proyecto, calidad y gasto se cierran el mismo día.

Esto es borrador de equipo hasta que los cuatro lo confirmen. El recuadro de Nicolás lo pone él.

---

## 3. A partir de los datos, ¿cuál es el balance de cierre y cuáles son las áreas de éxito?

**Idea central.** Al 9 de diciembre el piloto está donde el plan decía: hitos en fecha, gasto igual a la base, calidad dentro del umbral medido, y el canal de asistencia afuera.

| Indicador | Al 9 dic 2026 | Lectura |
| --- | --- | --- |
| Hitos | **4 en fecha** | 19 oct, 9 nov, 4 dic, 9 dic. Puntaje escrito: **4 / 5** el 19 oct |
| Avance | **100 %** | De la línea base, no de un plan nuevo |
| Gasto | **US$ 18.810** | Igual a la base. Desviación **0 %** |
| Techo | **US$ 20.700** | No se pidió de nuevo. El 21.040 no está autorizado |
| Contingencia | **US$ 1.890 · sin uso** | No hubo acta para abrirla |
| Calidad | **3 / 1.000** el 19 oct | Umbral ≤ 5. **0** bloqueantes. Después, **sin base nueva** (verde, no rojo) |
| C-05 | **Diferido** | No hay métrica de chatbot porque no operó |

Serie de gasto, si piden el camino: 10.346 → 14.672 → 18.434 → 18.810.

**Áreas de éxito.** El primer corte se aceptó, justo en el mínimo, y las fechas siguientes se sostuvieron. El gasto no se adelantó al trabajo. La reserva sigue entera. Lo que se midió de calidad quedó bajo el umbral, con los defectos ya corregidos. Seis solicitudes se miraron antes de construir.

**Si piden un porcentaje de sprint al cierre.** No lo doy. La meta es ≥ 80 %. Al 19 de octubre Trello y Excel coinciden en cero bloqueos. No hay export de Trello al 9 de diciembre en el repositorio. Nicolás lo deja como respaldo. Hasta entonces, inventar el porcentaje sería otra cifra sin fuente.

**Si piden hogares, energía o subsidio.** El caso no trae esos números. El informe muestra kits y fallas, no una tonelada ni un monto de subsidio.

---

## 4. ¿Cuál fue su contribución y qué aprendizajes destaca?

**Idea central.** Cuidé que el informe se pudiera creer y que la calidad no se pintara de un color que la medición no sostiene.

- **Impacto y traspaso.** Ficha de los nodos 5 y 7: quién recibe el reporte, qué dato lo sostiene, taller y frontera del 9 de diciembre.
- **Calidad.** Dejé el 19 de octubre en 3 por cada 1.000, menores y corregidos, cero bloqueantes, semáforo verde. Noviembre y diciembre quedan «sin base nueva», no en 3 repetido ni en 5 de mentira.
- **Lámina 2.** Traduje gasto, hitos, calidad y cambios a una sola lectura para dirección y donantes.
- **Retrospectiva.** Dejé el borrador de fortalezas, debilidades y el procedimiento de cierre de sprint. Falta el visto bueno de los cuatro.

**Aprendí** que un semáforo verde sin medición nueva también miente, igual que uno rojo. La celda vacía, dicha a tiempo, es un dato.

No dirigí el proyecto (Giannina). No modelé inventario ni tickets (Nicolás). No llevé el Excel de gasto ni la nube (Ari).

---

## Si se traban o preguntan fuera de rol

**¿Quién dirige?** Giannina.

**¿El techo subió?** No. Sigue en US$ 20.700. C-05 está diferido. El detalle de API y contingencia lo sostiene Ari.

**¿PMBOK 7 u 8?** El ramo usa la **sexta**. Si nombro otra edición, lo digo.

**¿Y si el tiempo alcanzó para un módulo más?** Sin mover fecha o techo, eso es alcance de más. Vuelve al registro de cambios.
