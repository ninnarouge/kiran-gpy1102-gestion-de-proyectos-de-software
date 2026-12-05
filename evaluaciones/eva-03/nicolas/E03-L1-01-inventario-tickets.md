# E03-L1-01 · Inventario, tickets y datos de hogares

**Quién:** Nicolás Barra (backend e inventario).
**Para:** lámina 1 (mapa de integración, Giannina). Corte: **9 de diciembre de 2026**.
**Uso:** ficha corta para que Giannina arme el nodo de inventario y tickets sin reescribirlo.

---

## Qué componentes hay

1. **Inventario vivo:** comunidad, hogar, kit y responsable. Cada kit tiene hogar y responsable asignados.
2. **Estado del kit:** solo tres estados: **activo**, **en falla** o **dado de baja**. Un kit dado de baja deja de contar como activo en el informe.
3. **Tickets:** nacen desde un kit con falla. Se asignan al técnico local. No se pierden en WhatsApp.
4. **Datos del hogar:** solo lo mínimo (comunidad, hogar, kit, estado). Quién ve cada dato está en los roles de Ari (E03-L1-02).
5. **Reporte de impacto:** sale de la misma operación de inventario y tickets. El patrocinador recibe el reporte, no la base.

## Flujo para la lámina

**kit → estado → ticket → reporte**

- Terreno carga o actualiza el estado por lote cuando no hay señal (dato de Ari).
- El tablero y los tickets leen del mismo inventario.
- El reporte del 4 de diciembre y el del cierre salen de ese mismo registro.

## Relación con el soporte local

El técnico local es quien carga estados y atiende tickets. Sin su carga, el dato no es verdadero y el informe de impacto no se sostiene (retrospectiva, E03-L3-01).

## Qué queda fuera (frontera proyecto / operación)

- App para cada familia.
- Segundo punto de acopio.
- Lago de datos completo.
- Modelo propio.
- Canal de asistencia (C-05): **diferido**; no está en este flujo.

Cuando el técnico atiende tickets todos los días sin el equipo, eso es **operación**, no proyecto.

---

## Criterios de aceptación (revisión)

- [ ] Nombra componentes, flujo kit → estado → ticket → reporte y relación con el soporte local.
- [ ] Explica qué queda fuera.
- [ ] Cabe en una página y Giannina la usa sin reescribirla.
