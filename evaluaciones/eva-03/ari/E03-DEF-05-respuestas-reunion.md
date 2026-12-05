# E03-DEF-05 · Respuestas a las cuatro preguntas — Ari Araya

**Quién:** Ari Araya (infraestructura y nube).  
**Reunión:** cierre del piloto Kiran, 9 de diciembre de 2026.  
**Sostén:** lámina 1 (nodo 6), `E03-L1-02`, `E03-L2-01`, `E03-L2-07`, `E03-L3-06`.  
**No leer** el Excel ni este archivo. Idea central → desarrollo → ejemplo. El docente puede preguntar cualquiera de las cuatro.

Giannina abre. Skarlett muestra cifras. Tú sostienes techo, nube y C-05. También tienes que poder hablar de integración y de lecciones del equipo.

---

## 1. ¿Cómo se integra Kiran en la organización y cómo se relaciona con sus otros flujos?

**Idea central.** La nube no es un producto aparte: es el piso donde corren inventario, tablero, tickets e informe, con roles que deciden quién ve qué.

Kiran se inserta en tres flujos que ya tenía la empresa social: el técnico en terreno, las decisiones de dirección y la rendición a donantes. El aplicativo vive en un **ambiente de piloto**, distinto del de pruebas. El técnico carga estados **por lote** cuando no hay señal; eso entra al inventario; el tablero ordena la visita; el ticket nace del kit en falla; el informe a donantes sale de esa misma operación. Los hogares no usan la app.

La base técnica (cuenta 6 de la EDT) cuida tres cosas: **roles de acceso**, **datos mínimos del hogar** y **ambiente en la nube**. El soporte ve kits y tickets de su comunidad, no exporta la base. Dirección ve el tablero. El patrocinador recibe el **reporte**, no la base. Secretos fuera de Git.

En paralelo va el control del proyecto: Project Libre (fechas), Trello (sprint) y el Excel (gasto quincenal y consola de nube). Si Trello avanza y el Excel no, el costo miente. El registro de cambios actualiza el plan **antes** de construir.

Cuando el técnico atiende tickets todos los días, eso ya no es proyecto: es **operación**. El 9 de diciembre se traspasa. Infra no abre un segundo ambiente ni un segundo punto de acopio.

**Ejemplo (lámina 1).** Un kit pasa a falla sin señal. El técnico lo registra en el lote. Al sincronizar, el estado llega al ambiente piloto, no al de pruebas. El tablero lo muestra caído; nace el ticket; al cerrar, si va a baja, deja de contar como activo. El informe mensual refleja eso. Nadie le manda la base de hogares al donante.

**Si piden más.** Carga por lotes = conectividad irregular (EEF). Privacidad: qué se guarda, dónde (nube), quién entra, qué sale — ISO/IEC 27701, sin recitar leyes de India. COBIT: quién aprueba un acceso. C-05 no está en este flujo: quedó diferido; el soporte sigue siendo humano.

---

## 2. ¿Cuáles son las lecciones aprendidas y las áreas de mejora del equipo?

**Idea central.** Controlamos bien el techo porque no construimos sin autorización. Lo que hay que mejorar es poner el tope de nube **en la solicitud de cambio**, no después, y no sobrecargar a un rol al aceptar trabajo nuevo.

- **No financiar en silencio.** Pedimos US$ 21.040 para el canal de asistencia. No se autorizó. No se construyó. API US$ 0. Si lo hubiéramos “absorbido” dentro de los 20.700, la contingencia o el soporte humano habrían pagado el experimento.
- **Medir antes de prometer.** No hay un ahorro en dólares de soporte: el canal no operó y el acta no lo midió.
- **Una sola fuente de cifras.** El Excel es la fuente. En Eva 1 la contingencia se rotuló 12 %; US$ 1.890 es el 10 % de la base de US$ 18.810. Se corrigió el rótulo, no el monto.
- **Capacidad.** La matriz mostró sobrecarga (dirección en el tablero, backend en inventario, técnico en tickets). Infra no se come esas horas, pero el hosting no salva un plan si el técnico a 0,4 FTE no carga. En un próximo proyecto, la carga por rol se mira **antes** de aceptar el cambio.
- **Sincronizar herramientas.** Libre, Trello y Excel tienen que decir lo mismo en cada corte. Eso es un paso de cierre de sprint, no un arreglo la noche anterior.

**Cierre.** Mi recuadro en la lámina 3: el gasto cada quince días y no construir el canal sin techo evitó que la API se comiera la contingencia. En el próximo proyecto el tope de nube y la regla del 10 % van **escritos en la solicitud**, antes de construir.

---

## 3. A partir de los datos, ¿cuál es el balance de cierre y cuáles son las áreas de éxito?

**Idea central.** Cerramos el 9 de diciembre conforme a la línea base: 100 % de avance, gasto igual a la base, techo sin mover, C-05 afuera.

| Indicador | Al 9 dic 2026 | Lectura |
|---|---|---|
| Gasto ejecutado | **US$ 18.810** | 100 % de la base |
| Techo aprobado | **US$ 20.700** | No se redimensionó |
| Desviación vs plan | **0 %** | Umbral 10 %: no se detuvo gasto |
| Contingencia | **US$ 1.890 · sin uso** | Sin acta, no se abre |
| API | **US$ 0 / 120** | Tope listo; no se usó |
| C-05 | **Diferido** | Pedido de US$ 21.040 no autorizado |

Serie de gasto (el 19 oct **no se toca**): 10.346 → 14.672 → 18.434 → **18.810**. El costo acompañó al trabajo; no se adelantó.

Puesta en marcha = esos 18.810. Hosting día a día **después** del traspaso = operación de la empresa social, no este proyecto.

**Áreas de éxito.** Cuatro hitos en fecha. Gasto = plan. Ningún módulo de API construido sin techo. Contingencia intacta. Calidad dentro de umbral (3 defectos / 1.000 al 19 oct, sin bloqueantes).

**Si piden el 10 %.** Si la desviación supera 10 %, se detiene el gasto **no comprometido** (incluida una API). Aquí no hizo falta. Hundidos del estudio de terreno (US$ 2.800) siguen **fuera** del techo.

---

## 4. ¿Cuál fue su contribución y qué aprendizajes destaca?

**Idea central.** Sostuve el piso técnico y el control de plata: ambientes, accesos, Excel quincenal y que C-05 no se construyera sin techo.

- **Ambientes y despliegue.** Pruebas distintas del piloto. Secretos fuera de Git. El técnico carga sin sesión permanente.
- **Accesos.** Roles: soporte no exporta hogares; donante no ve la base.
- **Gasto.** Excel + consola cada quince días. Serie 10.346 → 18.810, desviación 0 %.
- **C-05.** Tope de API US$ 120 y efecto en el techo. Al diferirse, dejé visible que no hay caja extra ni techo de 21.040.

**Aprendí** que una nube “barata” se come el plan si el cambio no trae tope. El control va **en** la solicitud, no después de desplegar.

No dirigí el proyecto (eso es Giannina). No modelé el inventario (Nicolás). No cerré calidad ni el informe a donantes (Skarlett).

---

## Si se traban o preguntan fuera de rol

**¿Quién dirige?** Giannina. El acta le da autoridad.

**¿Los tipos de costo se suman?** No. Fijo, variable, directo e indirecto clasifican. El techo es 20.700. Hundidos no entran.

**¿PMBOK 7 u 8?** El ramo usa la **sexta**. Si nombro otra, digo la edición.

**¿Un módulo más si da el tiempo?** Scope creep. Sin mover fecha o techo, se rompe la triple restricción.
