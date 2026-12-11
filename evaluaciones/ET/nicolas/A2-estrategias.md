# A2 · Estrategias contextualizadas

Dos láminas. Nicolás las dice en 1:10, después de Giannina. En el recorrido se proyecta la primera. La segunda se abre si preguntan cómo cada estrategia responde al caso.

Fuente: `PRODUCT.md`, `docs/caso-de-estudio.md`, plan de la Evaluación 1 (`capa-scrum.md` y `Cronograma-actividades.csv`), mapa de integración de la Evaluación 3 y contraste de alcance del cierre. No hay cifras nuevas. Las del cierre están en `../README.md`.

Las láminas 4 y 5 de `../presentacion/index.html` ya muestran el mapa y las estrategias. Este texto es el que se dice y el respaldo si piden el detalle del inventario, del cronograma o de las herramientas.

El caso es la provisión de energía sostenible en comunidades desfavorecidas. Una empresa social arma un piloto. Kiran no instala paneles, no fabrica kits y no tiende red. El software tiene que dejar ver el estado real de los kits, abrir una falla y mostrar impacto sin armar un Excel a mano.

## Lámina A2.1 · Estrategias usadas en Kiran

Título: Cada estrategia responde a una condición del caso.

| Estrategia | Condición del caso | Qué se hace | Evidencia |
| --- | --- | --- | --- |
| Alcance acotado al software | El caso pide visibilidad, falla e impacto. Instalar paneles es otro proyecto. | Entra inventario, tablero, tickets e informe. Queda fuera fabricar o instalar kits, la app por familia, el segundo punto de acopio y operar después del traspaso. | EDT con regla del 100 %: si no está en la EDT, no se hace. |
| Estado verdadero del kit | El informe a quien financia solo sirve si el dato de terreno es cierto. Un kit fantasma contado como activo miente el impacto. | Cada kit tiene comunidad, hogar y responsable, y uno de tres estados: activo, en falla o dado de baja. La baja lo saca del activo. | Paquetes 2.1, 2.2 y 2.3. Hito 8.1, inventario validado, 19 de octubre. |
| Una sola fuente | Señal irregular. El técnico carga por lotes cuando no hay conexión. | Inventario, tablero, ticket e informe leen el mismo estado. Terreno, tablero e informe no pueden decir cosas distintas. | Mapa de integración. Riesgo controlado: datos incoherentes. |
| Soporte humano y ticket asignable | La empresa social opera con un técnico local, no con una app por familia. Las fallas se perdían en WhatsApp. | El ticket nace de un kit en falla y se asigna a ese técnico. El soporte local entra al Sprint Review, no al Daily. | Paquetes 4.2 y 4.3. Hito 8.3, tickets en terreno, 1 de diciembre. |
| Enfoque híbrido | El informe del 4 de diciembre no se mueve: el financiamiento es mixto. El terreno sí corrige pantallas y el flujo. | Predictivo: estados, privacidad y calendario de reportes. Adaptativo: Sprint 0 más S1 a S4. Lo que no cabe vuelve al backlog. El sprint no se alarga. | `capa-scrum.md`. PMBOK 6.ª para la línea base. |
| Roles y recurso frágil | Equipo de cuatro. El técnico local no está a tiempo completo y de él depende que el dato sea verdad. | Inventario y tickets: Nicolás. Dirección y tablero: Giannina. Nube y privacidad: Ari. Impacto y traspaso: Skarlett. El técnico carga estados y atiende tickets. | EDT por entregable, no por cargo. RBS: personas, tecnología, instalaciones y financieros. |
| Datos mínimos del hogar | El hogar recibe el efecto de la mantención. En esta fase no usa la aplicación. | Se guarda comunidad, hogar, kit y estado. Roles de acceso. El patrocinador recibe el informe, no la base. | Paquetes 6.1 y 6.2. |

Herramientas, y para qué se usa cada una:

| Herramienta | Qué sostiene | Qué no es |
| --- | --- | --- |
| Project Libre | Fechas, predecesoras, ruta crítica e hitos, del 14 de septiembre al 9 de diciembre. | No es el tablero del sprint. |
| Trello | Trabajo del sprint, tarjetas en curso y bloqueos. Límite de 2 tarjetas por persona. | No es el cronograma oficial. |
| Excel | Gasto quincenal e indicadores del corte. | No reemplaza el estado del kit. |
| Git | Código y documentos del equipo, con ramas. | No guarda datos reales de hogares. |

El Gantt de Project Libre es la evidencia del cronograma. La captura de Trello del 19 de octubre es el corte medido: no se usa para afirmar un porcentaje de sprint al 9 de diciembre.

Texto dicho, 1:10:

> Las estrategias salen del caso, no de una lista genérica. Kiran no instala paneles: el alcance es inventario, tablero, tickets e informe. En terreno la señal es irregular, así que el técnico carga el estado por lotes. Ese estado tiene que ser verdadero: cada kit con hogar, responsable y activo, en falla o dado de baja. El ticket nace de esa falla y se asigna al soporte local, para que no se pierda en WhatsApp. El informe sale del mismo registro. Por eso la regla es una sola fuente. Si el estado miente, el tablero y el informe también. El plan es híbrido: los estados y la fecha del informe quedan fijos, y el tablero avanza en sprints. Skarlett, el cambio se evalúa antes de construir.

## Lámina A2.2 · Por qué esas estrategias, y no otras

Título: La estrategia responde a una necesidad del caso.

| Necesidad del caso | Estrategia | Qué queda fuera | Por qué esa exclusión |
| --- | --- | --- | --- |
| Ver el estado real de los kits | Inventario vivo y tres estados. Hito del 19 de octubre. | Kits sin hogar ni responsable. | Sin dueño, el estado no se puede verificar. |
| Abrir una falla sin perderla | Ticket desde el kit, asignado al técnico. | Foto en el ticket. | Empujaba el informe del 4 de diciembre. |
| Que el técnico vea qué atender primero | Priorización visual, C-06, solo si cabe y sale otra historia. | Cambiar los estados del kit. | La cola ordena. No redefine activo, falla o baja. |
| Mostrar impacto sin armar un Excel a mano | Informe desde la operación. Hito del 4 de diciembre. | App para cada familia y segundo punto de acopio. | El hogar no es usuario en esta fase. Un segundo acopio no tiene capacidad ni fecha. |
| Sostener el soporte con señal irregular | Carga por lotes y soporte humano. | C-05, canal de asistencia. | Pidió techo de US$ 21.040. No se autorizó. No se construyó. API en US$ 0. |
| Proteger el dato del hogar | Datos mínimos y roles. | Lago de datos completo y modelo propio. | Fuera del 100 % de la EDT. Sin capacidad de integración. |
| Llegar al informe en fecha | Ruta crítica sin holgura y timebox del sprint. | Alargar el 4 de diciembre porque una historia quedó a medias. | Lo que no cabe vuelve al backlog. |

### Cómo se vinculan alcance, cronograma y recursos

El alcance define el trabajo: siete frentes de la EDT, desde el acta hasta el traspaso. El cronograma pone ese trabajo en 63 días hábiles, de lunes a viernes, del 14 de septiembre al 9 de diciembre. Los recursos dicen con quién y con cuánto se hace: cuatro personas, el técnico local como recurso frágil, y un techo de US$ 20.700 sobre una base de US$ 18.810.

La cadena crítica es inventario, tablero, tickets, prueba en terreno, reporte y traspaso. En esa cadena la holgura es cero. Si una de esas actividades se atrasa, se mueve el cierre. En caminos paralelos sí hay holgura: 23 días en 6.4 y 25 días en 5.2 y 5.3. Diecisiete no es holgura: es lo que dura otro camino.

La prueba en terreno, paquete 4.4, no tenía una sola duración fiable. Se estimó con PERT: optimista 5 días, más probable 7, pesimista 13. El más probable pesa cuatro veces. El resultado es 7,67 y el plan deja 8 días. El peor caso ya está dentro de esos 8. No se suman 13 después. Si el terreno se va a 13, se come la reserva del sprint. No se mueve el 4 de diciembre.

Los sprints son el ritmo, no la ruta crítica:

| Sprint | Fechas | Meta | Hito |
| --- | --- | --- | --- |
| Sprint 0 | 14 sep – 13 oct | Acta, inventario, roles y ambiente. 22 días hábiles. | Prepara el 19 de octubre. |
| S1 | 14 – 27 oct | El técnico ve la comunidad. | 8.1, 19 de octubre. |
| S2 | 28 oct – 10 nov | El técnico abre un kit y entiende el estado. | 8.2, 9 de noviembre. |
| S3 | 11 – 24 nov | Una falla nace como ticket asignable. | Prepara el 1 de diciembre. |
| S4 | 25 nov – 9 dic | Terreno prueba. El donante recibe dato real. | 8.3 el 1 dic, 8.4 el 4 dic, 8.5 el 9 dic. |

En S1 a S3 el sprint dura 10 días hábiles y se comprometen 8. El 20 % queda libre. S4 dura 11 días. Si una historia no alcanza, vuelve al backlog.

El flujo que se nombra si preguntan es kit, estado, ticket y reporte. Cuando el técnico atiende tickets todos los días, eso ya es operación, no proyecto. El traspaso es el 9 de diciembre.

Texto dicho, si abren esta lámina:

> Cada estrategia responde a una necesidad del piloto. El estado verdadero permite creer el informe. El ticket asignado evita que la falla se pierda. El informe sale de la operación, sin una app por familia. El soporte sigue siendo humano: el canal de asistencia pidió un techo que no se autorizó y no se construyó. El alcance cabe en 63 días hábiles y en el techo de US$ 20.700. La ruta crítica no tiene holgura, y el sprint no se alarga para meter una historia. Lo que no cabía quedó fuera, y el alcance del software se sostuvo.

## Confirmación del alcance en A1

Revisada la lámina de plan y la de lectura. El alcance es el software del piloto: inventario, tablero, tickets e informe. Instalar paneles, fabricar kits, la app por familia y el segundo punto de acopio quedan fuera. Si el alcance crece, se miran el hito y el techo antes de aceptarlo.

La frase de alcance de A1 se confirma. La debilidad de alcance que se deja escrita es esta: el plan acotó bien el software, pero el dato depende de quien no está a tiempo completo. Si el técnico no carga el estado, el inventario deja de ser verdadero y el informe no se sostiene. Esa dependencia no cambia el alcance. Cambia cómo se cuida. Las debilidades que A1 ya nombra —dirección y construcción en la misma persona, calidad sin medición en cada corte, y tope de nube fuera de la solicitud— no se reescriben aquí.

Confirmo el alcance para la defensa. El techo lo confirmó Ari: US$ 20.700, base US$ 18.810 y contingencia US$ 1.890 al 10 %.

## B1 · Alcance, recursos y cronograma

Unos 45 segundos. La voz principal es Nicolás.

> El alcance, el cronograma y los recursos se definieron juntos. El alcance es el software: inventario, tablero, tickets e informe, partido en la EDT. Instalar paneles queda fuera. El cronograma lo pone en 63 días hábiles, del 14 de septiembre al 9 de diciembre de 2026, con hitos el 19 de octubre, el 9 de noviembre, el 4 de diciembre y el 9 de diciembre. La ruta crítica va del inventario al traspaso y no tiene holgura. El recurso es un techo de US$ 20.700 sobre una base de US$ 18.810, con cuatro personas, el técnico local y una contingencia de US$ 1.890, el 10 % de la base. Si el alcance crece, se miran el hito y el techo antes de aceptarlo. Project Libre guarda las fechas, Trello el trabajo y Excel el gasto.

Si piden las herramientas, se nombran esas tres y Git. Si piden la estrategia de alcance, se nombra la EDT y la regla del 100 %. Si piden la del cronograma, se nombra CPM en la ruta crítica y PERT en la prueba en terreno. Si piden la de recursos, se nombra el equipo de cuatro, el técnico local y el techo.

## B3 · Cambios, con el estado verdadero del kit

Se ensaya. La decisión la dice Giannina. Si la pregunta llega acá, el ejemplo es el estado del kit.

> Un cambio no entra si rompe el estado verdadero del kit o si mueve un hito. Los estados activo, en falla y dado de baja no se descubren en el sprint: si cambian, es control de cambios. La foto en el ticket se rechazó porque desplazaba el informe del 4 de diciembre. La priorización visual, C-06, solo entra si sale otra historia y no cambia esos estados. El canal de asistencia, C-05, pidió un techo de US$ 21.040. No se autorizó y no se construyó. Un ticket sin hogar, responsable o estado verificado hace que el tablero no diga la verdad. Por eso, antes de una vista o de un cambio, se cuida esa integridad. El plan inicial siguió con los mismos hitos, el mismo techo de US$ 20.700 y el mismo gasto de US$ 18.810.

Si piden el proceso completo, se nombran los cinco pasos y se devuelve el detalle a Skarlett: identificar, evaluar, decidir, actualizar el plan y construir.

## B6 · Fortaleza, dificultad y lección

La dice Nicolás y nadie más. La tarjeta de la retrospectiva ya tiene la lección: primero el estado verdadero del kit, después la vista o el cambio.

> Mi aporte fue el inventario y el flujo de tickets, y la parte técnica de los cambios. En el plan, ese tramo es el modelo de datos, los estados del kit, el flujo de tickets y la asignación al soporte local. La fortaleza fue cuidar que el estado del kit fuera verdadero antes de mostrar el tablero o el informe. La dificultad fue que ese dato depende del técnico local, que no está a tiempo completo, y que al 9 de diciembre no hay export de Trello para afirmar un porcentaje de sprint. La lección es cerrar la integridad del inventario antes de construir la pantalla que la muestra, y no afirmar un avance que la fuente del corte no sostiene.

No digas que dirigiste el piloto (Giannina), que cerraste la calidad (Skarlett) ni que llevaste el Excel de la nube (Ari). No afirmes código de backend: en el repositorio la evidencia de este tramo es documentación, inventario y control de cambios.

## Cifras que no se reabren

Avance 100 %. Gasto US$ 18.810, desviación 0 %. Techo US$ 20.700. Contingencia US$ 1.890 sin uso. API US$ 0 de un tope de 120. Calidad 3 / 1.000 el 19 de octubre; noviembre y diciembre, sin base. C-05 diferido. El porcentaje de sprint al 9 de diciembre no se afirma.
