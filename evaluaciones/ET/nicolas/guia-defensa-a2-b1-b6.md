# Guía de defensa · Nicolás Barra

Examen transversal. El equipo tiene 15 minutos, preguntas incluidas. Tú no lees la lámina. Dices la idea, un ejemplo y te detienes.

Tu voz principal es A2 y B1. B6 la dices tú y nadie más. B3 la ensayas con el estado verdadero del kit. Si la pregunta te cae a ti, respondes igual.

Las cifras son las del cierre del 9 de diciembre de 2026, congeladas en `../README.md`. El porcentaje de sprint al 9 de diciembre no se afirma: no hay export de Trello de ese corte.

El detalle largo, con tablas, está en `A2-estrategias.md`. Aquí va lo que se dice.

## Qué lámina abres

| Lámina | Qué es | Quién la dice en el recorrido |
| --- | --- | --- |
| 4 | A2, mapa de integración | Tú, cerca del minuto 1:00 |
| 5 | A2, estrategias del caso | Tú, si preguntan el detalle |
| 11 | Retrospectiva. Tu tarjeta es la segunda | Tú, sin leer |

En el recorrido hablas unos 70 segundos. Dices dos estrategias del caso, con ejemplo, cierras con la regla del estado verdadero del kit y le pasas la palabra a Skarlett.

## A2 · Lo que dices

> Las estrategias salen del caso, no de una lista genérica. Kiran no instala paneles: el alcance es inventario, tablero, tickets e informe. En terreno la señal es irregular, así que el técnico carga el estado por lotes. Ese estado tiene que ser verdadero: cada kit con hogar, responsable y activo, en falla o dado de baja. El ticket nace de esa falla y se asigna al soporte local, para que no se pierda en WhatsApp. El informe sale del mismo registro. Por eso la regla es una sola fuente. Si el estado miente, el tablero y el informe también. El plan es híbrido: los estados y la fecha del informe quedan fijos, y el tablero avanza en sprints. Skarlett, el cambio se evalúa antes de construir.

Si preguntan por qué no es una lista genérica, se agrega una condición: la empresa social, el soporte humano, la señal irregular y el hogar que no usa la app en esta fase.

## B1 · Alcance, recursos y cronograma · 10 %

> El alcance, el cronograma y los recursos se definieron juntos. El alcance es el software: inventario, tablero, tickets e informe, partido en la EDT. Instalar paneles queda fuera. El cronograma lo pone en 63 días hábiles, del 14 de septiembre al 9 de diciembre de 2026, con hitos el 19 de octubre, el 9 de noviembre, el 4 de diciembre y el 9 de diciembre. La ruta crítica va del inventario al traspaso y no tiene holgura. El recurso es un techo de US$ 20.700 sobre una base de US$ 18.810, con cuatro personas, el técnico local y una contingencia de US$ 1.890, el 10 % de la base. Si el alcance crece, se miran el hito y el techo antes de aceptarlo. Project Libre guarda las fechas, Trello el trabajo y Excel el gasto.

| Si preguntan | Qué se agrega |
| --- | --- |
| Estrategia de alcance | EDT por entregable. Regla del 100 %: si no está en la EDT, no se hace. |
| Estrategia de cronograma | CPM en la ruta crítica. PERT en la prueba en terreno: 5, 7 y 13 días, plan de 8. |
| Estrategia de recursos | Cuatro roles, técnico local como recurso frágil, techo y contingencia. |
| Herramientas | Project Libre, Trello, Excel y Git. Trello no es el cronograma oficial. |
| Holgura | Cero en la ruta crítica. 23 días en 6.4 y 25 en 5.2 y 5.3. |
| Sprints | Sprint 0 y S1 a S4. En S1 a S3 se comprometen 8 de 10 días. |

## B2 · Caso e integración · 10 %

La dice Giannina. Si te toca, te quedas en el inventario y el ticket:

> Kiran no instala paneles. El técnico registra el estado del kit, el tablero muestra lo que está caído, el ticket nace de esa falla y el informe sale de esa misma operación. El riesgo era que terreno, tablero e informe dijeran cosas distintas. Lo controlamos con una sola fuente, validación en terreno y traspaso formal el 9 de diciembre. Desde esa fecha es operación, no proyecto. El hogar no usa la aplicación en esta fase.

## B3 · Cambios y decisiones · 15 %

La dice Giannina. Si te toca:

> Un cambio no entra si rompe el estado verdadero del kit o si mueve un hito. Los estados activo, en falla y dado de baja no se descubren en el sprint: si cambian, es control de cambios. La foto en el ticket se rechazó porque desplazaba el informe del 4 de diciembre. C-06, la cola visual, solo entra si sale otra historia y no cambia esos estados. C-05 pidió un techo de US$ 21.040. No se autorizó y no se construyó. Un ticket sin hogar, responsable o estado verificado hace que el tablero no diga la verdad. El plan siguió con los mismos hitos, el techo de US$ 20.700 y el gasto de US$ 18.810.

## B4 · Viabilidad · 10 %

La dice Ari. Si te toca, no calculas una rentabilidad.

> El objetivo cabe en el techo. Inventario, tablero, tickets e informe se entregaron con un gasto de US$ 18.810, igual a la base, bajo el techo de US$ 20.700. C-05 pedía US$ 21.040 y no se construyó. No hay una rentabilidad en dinero porque el caso no trae esos datos.

## B5 · Resultados · 10 %

La dice Skarlett. Si te toca, logro y límite van juntos.

> El piloto cerró donde el plan decía: cuatro hitos en fecha, avance 100 % y gasto de US$ 18.810. El límite es que la calidad tiene un real el 19 de octubre, 3 por cada 1.000, y noviembre y diciembre quedan sin base. No hay porcentaje de sprint al 9 de diciembre.

## B6 · Retrospectiva individual · 15 %

> Mi aporte fue el inventario y el flujo de tickets, y la parte técnica de los cambios. En el plan, ese tramo es el modelo de datos, los estados del kit, el flujo de tickets y la asignación al soporte local. La fortaleza fue cuidar que el estado del kit fuera verdadero antes de mostrar el tablero o el informe. La dificultad fue que ese dato depende del técnico local, que no está a tiempo completo, y que al 9 de diciembre no hay export de Trello para afirmar un porcentaje de sprint. La lección es cerrar la integridad del inventario antes de construir la pantalla que la muestra, y no afirmar un avance que la fuente del corte no sostiene.

No digas que dirigiste el piloto (Giannina), que cerraste la calidad (Skarlett) ni que llevaste el Excel de la nube (Ari).

## Si se traban

| Pregunta | Respuesta corta |
| --- | --- |
| ¿El techo subió? | No. Sigue en US$ 20.700. |
| ¿La contingencia es 12 %? | No. 1.890 dividido en 18.810 es 10 %. |
| ¿C-05 está hecho? | No. Quedó diferido. |
| ¿Cuál es el porcentaje de sprint al 9 de diciembre? | No se afirma. No hay export de Trello de ese corte. |
| ¿Los hogares usan la app? | No. En esta fase no son usuarios. |
| ¿Por qué híbrido y no Scrum solo? | El informe del 4 de diciembre está fijo y los estados del kit no se rediseñan en cada sprint. |
| ¿Qué pasa si la prueba en terreno dura 13 días? | Se come la reserva del sprint. No se mueve el 4 de diciembre. |
| ¿SPI o CPI? | No los informamos. El cierre escrito es avance 100 % y desviación de gasto 0 %. |
