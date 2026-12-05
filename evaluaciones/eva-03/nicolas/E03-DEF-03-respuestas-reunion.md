# E03-DEF-03 · Respuestas de Nicolás Barra a las cuatro preguntas

**Quién:** Nicolás Barra.
**Para:** reunión de cierre con partes interesadas (9 de diciembre de 2026).

Giannina abre y lidera la integración general. Tú sostienes **inventario, tickets y el estado de C-05 en lo técnico**. También debes poder responder las otras tres.

---

## 1. ¿Cómo se integra el software en la organización?

**Respuesta.** El inventario es la base. Cada kit tiene comunidad, hogar y responsable; su estado puede ser activo, en falla o dado de baja. Un ticket nace desde un kit con falla y se asigna al técnico local. El reporte de impacto sale de ese mismo registro.

**Ejemplo concreto.** Un kit en falla genera un ticket asignado al técnico. Cuando se repara, vuelve a activo. Si se da de baja, deja de contar en el informe.

**Si piden más.** Qué queda fuera: app por familia, segundo punto de acopio, lago de datos completo.

## 2. ¿Cuáles son las lecciones y las áreas de mejora?

**Respuesta.** Tres puntos de la retrospectiva que tienen que ver con mi tramo:

- El dato depende de quien no está a tiempo completo: sin la carga del técnico, el estado no es verdadero.
- Trello y Excel pueden separarse. Sin export de Trello al corte, no se afirma un porcentaje de sprint.
- Un canal nuevo se discute con techo antes de construirse (C-05).

**Comparación con Windows Vista.** Vista tenía un build lab que ocultaba el avance real. En Kiran, el riesgo equivalente es Trello sin export al corte. Por eso el avance se mide en una sola fuente y se revisa en cada corte.

**Lo que sí se adoptó (con evidencia):**
- Pedidos nuevos se evalúan antes de construir. Se evaluaron seis solicitudes y la foto en el ticket se rechazó porque empujaba el informe del 4 de diciembre.
- Estados del kit, privacidad y fecha de reporte se fijaron en la línea base. Si cambian, es control de cambios.
- C-05 quedó diferido, sin construir, con techo en US$ 20.700 y API en US$ 0.
- Contingencia de US$ 1.890 sin uso. Si la desviación supera el 10 %, se detiene el gasto no comprometido.
- Hitos con fecha de corte (19 oct, 9 nov, 4 dic y 9 dic), con gasto registrado en el tiempo.
- Límite de 2 tarjetas en curso por persona, y timebox: lo que no entra en el sprint vuelve al backlog.

**Lo que no se adoptó (y lo digo yo):** la calidad se midió solo el 19 de octubre y después quedó "sin base". Trello no tiene export al 9 de diciembre. Dirigir y construir en la misma persona sigue sin resolverse.

## 3. ¿Cuál es el balance de cierre y las áreas de éxito?

**Respuesta.** Cierre al 9 de diciembre conforme a la línea base: avance 100 %, gasto igual a la base (US$ 18.810), techo sin mover (US$ 20.700), contingencia sin uso, API en US$ 0, C-05 diferido.

**Lo que no digo.** Un porcentaje de sprint, si no tengo el export de Trello (E03-PRE-05). Tampoco una métrica de chatbot: no operó.

**Si piden más.** El estado de integridad de kits solo lo cito si tengo el export del inventario al corte.

## 4. ¿Cuál fue tu contribución al trabajo colectivo y qué aprendizajes destacas?

**Borrador basado en los commits de Eva 2 (revisar antes de la reunión):**

Mi aporte fue el control de cambios y la parte técnica del piloto. Redefiní C-05 como un chatbot de FAQ con canal de soporte, y lo dejé condicionado a la priorización de la cola (C-06), a un tope de API y a un corpus de FAQ curado. Preparé el presupuesto de GCloud y Gemini, el redimensionamiento del techo y las tablas de KPI con la protección de datos del lago (C-05d). En Eva 3 dejé mi tramo de inventario, tickets y el respaldo de sprint, con el texto de C-05 diferido. [CONFIRMAR: cifras de sprint y export de Trello, si ya están.]

Lo que más me llevo es que un cambio técnico se presenta con su costo y su condición desde el principio. Un pedido sin techo ni capacidad no se construye, aunque sea útil.

> **Nota:** en el repo no hay código de backend. La evidencia es de documentación y de presupuesto. Si en la reunión preguntan por código, no conviene afirmar más de lo que hay en los commits.

---

## Antes de la reunión

- [ ] Respuesta 4 escrita.
- [ ] Export de Trello al 9 de diciembre para la respuesta 3.
- [ ] Ensayo: respondiste al menos una pregunta fuera de tu tramo principal.
