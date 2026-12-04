# GPY1102 · Resumen académico de estudio

Material de estudio de alto valor para **Gestión de Proyectos de Software**.  
Base de trabajo: programa de asignatura, contenidos AVA de `EA1`, `EA 2` y `EA 3`, caso de estudio `Kiran` y documentos de apoyo del semestre.

> Este documento organiza, depura y profundiza los contenidos del curso para estudiar.  
> **No reemplaza** el material oficial del docente, pero sí lo convierte en una guía clara para preparar quiz, parciales, presentación y defensa oral.

## 1. Idea central del ramo

La asignatura enseña a **planificar, monitorear, controlar y cerrar** un proyecto de software durante todo su ciclo de vida, usando buenas prácticas, herramientas de la industria y criterios de gestión que permitan tomar decisiones con fundamento.

La lógica del ramo se entiende mejor así:

1. Primero se **define qué se va a hacer**.
2. Después se **ordena cómo se hará**.
3. Luego se **vigila si el proyecto sigue en plan**.
4. Si cambia algo, se **evalúa antes de actuar**.
5. Al final, se **cierra formalmente**, se documenta y se comunica lo aprendido.

En simple: no basta con "hacer software". Hay que **gobernar el proyecto** para que alcance, plazo, costo, calidad, recursos, riesgos e interesados sigan alineados.

## 2. Resultado de aprendizaje del curso

El programa organiza la asignatura en tres grandes bloques:

1. **RA1: Planificación del proyecto de software**
   - Definir alcance, recursos, cronograma y costos.
   - Analizar factores ambientales y estándares de la industria.
   - Definir estrategias de planificación.
   - Seleccionar herramientas adecuadas.

2. **RA2: Monitoreo y control**
   - Diseñar sistemas de seguimiento.
   - Gestionar cambios.
   - Asignar y controlar recursos.
   - Generar reportes de estado útiles para decidir.

3. **RA3: Cierre del proyecto**
   - Gestionar la integración del proyecto.
   - Realizar retrospectiva.
   - Documentar el cierre.
   - Comunicar resultados y lecciones aprendidas.

## 3. Cómo estudiar este ramo

Para estudiar bien, conviene mirar cada tema con cuatro preguntas:

1. **Qué es**.
2. **Para qué sirve**.
3. **Qué decisión permite tomar**.
4. **Cómo se ve en el caso `Kiran`**.

Si respondes esas cuatro preguntas de cada unidad, ya no repites definiciones de memoria: demuestras comprensión.

## 4. Unidad 1: planificación de proyectos de software

### 4.1 Qué significa planificar

Planificar un proyecto de software es **definir por adelantado** el trabajo que se realizará, el tiempo que tomará, los recursos que requerirá, el costo asociado, los riesgos visibles y la forma en que todo eso se coordinará.

Planificar **no es adivinar** el futuro.  
Planificar **sí es** reducir la improvisación y dejar por escrito una base para dirigir el trabajo.

### 4.2 Elementos mínimos de un plan preliminar

Un plan preliminar sólido debe dejar claro:

1. **Alcance**: qué incluye el proyecto y qué queda fuera.
2. **Entregables**: qué resultados verificables se deben producir.
3. **Recursos**: personas, herramientas, presupuesto e infraestructura necesaria.
4. **Cronograma**: actividades, secuencia, hitos y fechas.
5. **Costos**: cuánto costará ejecutar el proyecto.
6. **Supuestos y restricciones**: qué se da por cierto y qué limita al proyecto.
7. **Riesgos iniciales**: eventos que podrían afectar el cumplimiento del plan.

### 4.3 Alcance del proyecto

El alcance responde a la pregunta: **qué trabajo y qué resultado están comprometidos**.

Incluye:

1. Funcionalidades o entregables que sí se desarrollarán.
2. Límites del proyecto.
3. Criterios para aceptar el resultado.

No incluye:

1. Ideas futuras no aprobadas.
2. Deseos informales de partes interesadas.
3. Trabajo operativo que pertenece a la operación y no al proyecto.

**Ejemplo `Kiran`:**

- Sí entra: inventario, tablero, tickets de mantención e informe de impacto.
- No entra: instalar paneles, electrificar la región o crear una app masiva para cada familia.

### 4.4 Cronograma

El cronograma ordena el proyecto en el tiempo. No es solo una lista de tareas: muestra **duración, secuencia, dependencias, hitos y fechas comprometidas**.

Un cronograma sirve para:

1. Visualizar el recorrido completo del proyecto.
2. Detectar actividades críticas.
3. Medir atrasos.
4. Coordinar trabajo entre roles.

Ideas clave:

1. Si una actividad depende de otra, esa relación debe quedar explícita.
2. Los hitos son puntos de control importantes.
3. Un Gantt sin precedencias claras es solo dibujo, no planificación real.

**Ejemplo `Kiran`:** cortes del 19 de octubre, 9 de noviembre, 4 de diciembre y cierre del 5 al 9 de diciembre.

### 4.5 Recursos y costos

Planificar recursos significa identificar:

1. **Quién** hará el trabajo.
2. **Qué herramientas** necesita.
3. **Cuándo** estará disponible.
4. **Cuánto cuesta** usar esos recursos.

En software, los recursos suelen agruparse en:

1. **Humanos**: desarrolladores, QA, dirección de proyecto, soporte local.
2. **Financieros**: presupuesto base, contingencia, costos fijos y variables.
3. **Materiales o tecnológicos**: nube, repositorio, herramientas de planificación, planillas, ambientes.

Punto importante: un recurso escaso mal planificado se convierte rápido en cuello de botella.

### 4.6 Factores ambientales

Los factores ambientales son condiciones del entorno que influyen en el proyecto. No los decides libremente, pero sí debes analizarlos.

Los contenidos AVA destacan tres grupos:

1. **Entorno organizacional**
   - Cultura de trabajo.
   - Estructura organizacional.
   - Políticas y procedimientos.

2. **Regulaciones y cumplimiento**
   - Protección de datos.
   - Normas de seguridad.
   - Exigencias legales o institucionales.

3. **Avances tecnológicos**
   - Tecnologías emergentes.
   - Infraestructura disponible.
   - Nivel de madurez técnica del entorno.

Por qué importa:

1. Porque afecta decisiones de alcance y diseño.
2. Porque cambia la factibilidad del proyecto.
3. Porque puede generar riesgos o ventajas competitivas.

**Ejemplo `Kiran`:**

- Conectividad irregular en terreno.
- Datos sensibles de hogares.
- Necesidad de reportar a patrocinadores.
- Equipo pequeño y tiempo acotado.

### 4.7 Estándares de la industria

Los estándares ordenan la gestión y entregan lenguaje común.

En el material del curso aparecen principalmente:

1. **PMBOK 6.ª edición**
   - Base oficial del ramo.
   - Ordena áreas como alcance, tiempo, costo, integración, recursos, riesgos, calidad e interesados.

2. **CMMI**
   - Se enfoca en madurez y mejora de procesos.
   - Sirve para pensar cómo la organización eleva la calidad de su forma de trabajar.

3. **ITIL 4**
   - Aporta lógica de servicio, operación y buenas prácticas de soporte.
   - Útil cuando el software debe sostener atención, tickets y continuidad.

### 4.8 Metodologías de planificación

El curso compara dos enfoques principales.

#### a) Enfoque predictivo

Se usa cuando los requisitos son relativamente estables y el trabajo puede definirse con mayor claridad desde el inicio.

Características:

1. Fases más estructuradas.
2. Requisitos definidos tempranamente.
3. Mayor control formal.
4. Menor tolerancia al cambio no planificado.

Ventajas:

1. Alta previsibilidad.
2. Facilita seguimiento contra línea base.
3. Útil en entornos con exigencia de fechas y control documental.

Debilidad:

1. Responde peor cuando el contexto cambia rápido.

#### b) Enfoque adaptativo

Se usa cuando el proyecto necesita aprender mientras avanza.

Características:

1. Iteraciones.
2. Feedback continuo.
3. Flexibilidad.
4. Revisión frecuente de prioridades.

Ventajas:

1. Se adapta mejor a la incertidumbre.
2. Favorece innovación.
3. Mejora la alineación con necesidades cambiantes.

Debilidad:

1. Si no se controla bien, puede dispersar tiempo y recursos.

#### c) Enfoque híbrido

Es la combinación de elementos predictivos y adaptativos.

**Ejemplo `Kiran`:**

- Predictivo para inventario, privacidad, entregas y reportes comprometidos.
- Adaptativo para tablero, tickets y ajustes de implementación.

### 4.9 Herramientas de planificación

El material menciona herramientas como:

1. `Project Libre` o `Microsoft Project` para cronogramas y Gantt.
2. `Trello`, `Jira` o `Asana` para seguimiento de tareas y trabajo ágil.
3. `Excel` para KPI, presupuesto y dashboards.

La buena elección de herramientas depende de:

1. Tamaño del equipo.
2. Complejidad del proyecto.
3. Nivel de detalle requerido.
4. Necesidad de colaboración.

## 5. Unidad 2: monitoreo y control del proyecto

### 5.1 Qué es monitorear y controlar

Monitorear y controlar significa **comparar lo que está ocurriendo con lo que se planificó**, detectar desviaciones y aplicar decisiones correctivas.

No es vigilar por vigilar.  
Es convertir datos de ejecución en decisiones de gestión.

### 5.2 Qué se observa durante el control

Normalmente se controla:

1. Tiempo.
2. Costo.
3. Alcance.
4. Calidad.
5. Recursos.
6. Riesgos.
7. Satisfacción de interesados.

### 5.3 KPI e hitos

Los KPI son indicadores clave de rendimiento. Deben servir para responder una pregunta útil del proyecto.

Ejemplos frecuentes:

1. Porcentaje de cumplimiento de hitos.
2. Desviación del presupuesto.
3. Satisfacción del cliente o contraparte.
4. Densidad de defectos.
5. Cumplimiento de sprint o historias comprometidas.

Un KPI bueno debe ser:

1. Claro.
2. Medible.
3. Relevante.
4. Oportuno para decidir.

Los hitos, en cambio, son eventos importantes del cronograma.  
No miden rendimiento por sí solos, pero ayudan a verificar avance y compromisos.

### 5.4 Diseño de un sistema de monitoreo

Un sistema de monitoreo debe definir:

1. Qué se medirá.
2. Cómo se calculará.
3. Quién lo revisará.
4. Cada cuánto tiempo.
5. Qué acción se tomará si hay desviación.

Eso evita dos errores comunes:

1. Tener muchos datos sin decisión.
2. Detectar problemas demasiado tarde.

**Ejemplo `Kiran`:**

- `Project Libre` para línea base e hitos.
- `Trello` para trabajo semanal y bloqueos.
- `Excel` para consolidar indicadores y control financiero.

### 5.5 Monitoreo proactivo

El enfoque correcto no espera al problema grave.  
Busca señales tempranas:

1. atraso repetido;
2. sobrecarga de una persona;
3. aumento de defectos;
4. uso no planificado de presupuesto;
5. solicitudes de cambio recurrentes.

Monitorear de forma proactiva permite corregir antes de dañar un corte o una entrega.

## 6. Gestión de cambios

### 6.1 Idea principal

En un proyecto de software, el cambio no es una excepción rara: es una condición normal.  
La diferencia entre un proyecto sano y uno desordenado está en **cómo se gestiona** ese cambio.

Gestionar cambios significa recibir una solicitud, evaluarla, decidirla formalmente, implementarla si corresponde y luego hacer seguimiento.

### 6.2 Qué no es gestionar cambios

No es:

1. aceptar todo lo que se pide;
2. rechazar todo para "cuidar la fecha";
3. cambiar el proyecto por conversación informal;
4. incorporar trabajo nuevo sin tocar el plan.

### 6.3 Proceso básico de gestión de cambios

La secuencia que aparece en el material puede ordenarse así:

1. **Identificación**
   - Se reconoce una solicitud o necesidad de cambio.
   - Se registra su origen y su contenido.

2. **Evaluación**
   - Se analiza impacto en alcance, plazo, costo, recursos, riesgos y calidad.

3. **Aprobación o rechazo**
   - Se decide si el cambio entra, se posterga, se reemplaza o se rechaza.

4. **Implementación**
   - Se ejecuta de forma controlada, con responsable y plazo.

5. **Seguimiento**
   - Se comprueba si el cambio produjo el resultado esperado y si afectó otras áreas.

### 6.4 Criterios para evaluar un cambio

Antes de aprobar, conviene mirar:

1. valor que aporta;
2. urgencia real;
3. impacto en hitos;
4. costo adicional;
5. capacidad del equipo;
6. riesgo técnico u operativo;
7. coherencia con el alcance original.

### 6.5 Ejemplo aplicado en `Kiran`

En los documentos del caso aparecen cambios potenciales como:

1. agregar prioridad y evidencia fotográfica en tickets;
2. validar inventario en un segundo punto;
3. pedir un servicio externo para el informe;
4. enfrentar bloqueo prolongado de capacidad;
5. evaluar una capa de asistencia tipo FAQ o soporte guiado;
6. priorización visual en el tablero.

La lección importante es esta:  
**una solicitud identificada no equivale a trabajo aprobado**.

Primero se registra. Después se decide.

## 7. Gestión de recursos

### 7.1 Qué abarca

La gestión de recursos busca usar de forma viable y eficiente las personas, el dinero y los medios técnicos del proyecto.

Incluye:

1. identificar recursos;
2. estimarlos;
3. asignarlos;
4. controlar su uso;
5. optimizarlos cuando la capacidad no alcanza.

### 7.2 Tipos de recursos

1. **Humanos**
   - equipo de desarrollo;
   - dirección del proyecto;
   - QA;
   - soporte local.

2. **Financieros**
   - presupuesto base;
   - contingencia;
   - costos hundidos;
   - costos variables.

3. **Materiales y tecnológicos**
   - nube;
   - repositorios;
   - herramientas de gestión;
   - ambientes de prueba o despliegue.

### 7.3 Asignación y control

Asignar recursos bien significa poner el recurso correcto, en el momento correcto, en la actividad correcta.

Controlar recursos implica revisar:

1. sobrecarga;
2. subutilización;
3. conflictos de prioridad;
4. gasto acumulado;
5. disponibilidad futura.

### 7.4 Optimización

Optimizar no siempre significa "gastar menos".  
A veces significa:

1. redistribuir trabajo;
2. cambiar secuencia;
3. recortar alcance no esencial;
4. usar contingencia con justificación;
5. evitar cuellos de botella.

**Ejemplo `Kiran`:** el soporte local aparece como recurso escaso; por eso no conviene diseñar el plan suponiendo disponibilidad infinita.

## 8. Reportes de estado y avance

### 8.1 Para qué sirve un reporte

Un reporte de estado convierte la ejecución en información entendible para partes interesadas.

Debe permitir responder:

1. ¿Vamos en plan?
2. ¿Qué hito se cumplió o se atrasó?
3. ¿Cómo se están usando los recursos?
4. ¿Qué decisiones deben tomarse ahora?

### 8.2 Componentes de un buen reporte

1. Resumen ejecutivo.
2. Estado de hitos.
3. Progreso acumulado.
4. Desviaciones de tiempo y costo.
5. Riesgos o cambios relevantes.
6. Recomendaciones o decisiones pendientes.

### 8.3 Visualizaciones útiles

Según el material del curso, cada visual debe responder una pregunta.

Ejemplos:

1. semáforo para estado general;
2. curva de avance para progreso;
3. Gantt para actividades e hitos;
4. barras para carga por persona;
5. Kanban para bloqueos y trabajo en curso.

### 8.4 Qué vuelve valioso un reporte

No lo vuelve valioso que sea largo.  
Lo vuelve valioso que:

1. use datos verificables;
2. sea claro para su audiencia;
3. muestre desvíos;
4. sugiera acciones concretas.

## 9. Unidad 3: integración del proyecto

### 9.1 Qué es integración

La integración del proyecto asegura que todas las partes del trabajo funcionen de forma coherente.

Es la capa que evita que:

1. cada rol avance por separado;
2. aparezcan duplicidades;
3. se rompan dependencias;
4. el producto final se vuelva incoherente.

### 9.2 Requisitos de integración

El material destaca tres ideas:

1. **Compatibilidad**: que los componentes puedan convivir.
2. **Interoperabilidad**: que puedan comunicarse correctamente.
3. **Escalabilidad**: que el sistema pueda crecer sin colapsar.

### 9.3 Estrategias de integración

1. definir roles claros;
2. elegir herramientas de integración;
3. realizar pruebas de integración;
4. mapear dependencias;
5. mantener comunicación entre equipos;
6. revisar la coherencia de forma periódica.

### 9.4 Riesgos de integración

1. incompatibilidad técnica;
2. pérdida de datos;
3. atraso por dependencias no controladas;
4. conflicto entre equipos;
5. interrupciones del servicio.

### 9.5 Herramientas asociadas

El AVA menciona:

1. integración continua (`Jenkins`, `GitLab CI/CD`);
2. control de versiones (`Git`);
3. gestión de APIs (`Swagger`, `Postman`);
4. herramientas de coordinación (`Trello`, `Asana`).

## 10. Retrospectiva del proyecto

Aunque el contenido visible del AVA sobre retrospectiva aparece en capturas, su sentido dentro del programa es claro: **mirar el proyecto terminado o una etapa cerrada para extraer aprendizaje útil**.

La retrospectiva busca responder:

1. qué funcionó bien;
2. qué funcionó mal;
3. por qué ocurrió;
4. qué se repetiría;
5. qué se cambiaría en un proyecto futuro.

No es una sesión para buscar culpables.  
Es una práctica de mejora continua.

## 11. Documentación de cierre

### 11.1 Idea principal

Cerrar un proyecto no es solo dejar de trabajar.  
Es formalizar resultados, asegurar trazabilidad y dejar un registro útil para continuidad o aprendizaje.

### 11.2 Documentos clave de cierre

Según el material:

1. **Informe final**
   - resume objetivos, desarrollo, resultados y desvíos;

2. **Documentación técnica**
   - explica solución, estructura, funcionamiento y mantenimiento;

3. **Manuales de usuario**
   - permiten uso correcto del sistema por quienes lo recibirán.

### 11.3 Buenas prácticas documentales

1. claridad;
2. concisión;
3. precisión;
4. consistencia;
5. utilidad para terceros.

### 11.4 Proceso de cierre

1. revisar entregables;
2. evaluar resultados versus plan;
3. recopilar lecciones aprendidas;
4. formalizar entrega y archivo.

## 12. Presentación efectiva de resultados

### 12.1 Qué se evalúa realmente al presentar

Cuando presentas resultados, no solo se evalúa si sabes leer diapositivas.  
Se evalúa si puedes:

1. sintetizar información;
2. explicar decisiones;
3. defender resultados con datos;
4. adaptar el mensaje a la audiencia;
5. mostrar dominio individual del trabajo grupal.

### 12.2 Estructura recomendada

1. **Introducción**
   - objetivo de la exposición;
   - contexto breve;
   - agenda.

2. **Desarrollo**
   - metodología;
   - resultados;
   - análisis;
   - evidencia.

3. **Lecciones aprendidas**
   - qué se logró;
   - qué costó más;
   - qué se mejoraría.

4. **Cierre**
   - síntesis;
   - decisión, recomendación o siguiente paso.

### 12.3 Técnicas útiles

1. hablar con claridad;
2. usar datos concretos;
3. evitar exceso de texto;
4. usar gráficos simples;
5. mantener coherencia visual;
6. cuidar lenguaje corporal;
7. conectar el mensaje con los intereses de la audiencia.

### 12.4 Persuasión aplicada a proyectos

El material menciona tres ejes importantes:

1. **Credibilidad**
   - demostrar con hechos y evidencia.

2. **Lógica**
   - ordenar argumentos con causa y efecto.

3. **Conexión con la audiencia**
   - traducir hallazgos al lenguaje de quien decide.

En defensa oral esto es clave: no basta con decir "se hizo". Hay que explicar **por qué se hizo así** y **qué impacto tuvo**.

## 13. Caso de estudio: Windows Vista

El caso de Windows Vista se usa como advertencia sobre lo que ocurre cuando la gestión del proyecto falla.

Lecciones principales del caso:

1. un alcance mal definido produce expansión descontrolada;
2. incorporar funciones sin control rompe cronograma y arquitectura;
3. un monitoreo débil oculta el estado real del proyecto;
4. sin hitos de control efectivos, los problemas se acumulan;
5. riesgos técnicos ignorados se transforman en atrasos y pérdida de calidad;
6. la desalineación entre equipos afecta integración y decisiones.

La idea de fondo es simple:  
**un proyecto técnicamente ambicioso puede fracasar si está mal gestionado**.

## 14. Relación entre todas las unidades

Una forma correcta de ver el curso es esta:

1. **Planificación** define la línea base.
2. **Monitoreo y control** compara la realidad contra esa línea base.
3. **Gestión de cambios** actualiza el proyecto sin romper su integridad.
4. **Gestión de recursos** sostiene la viabilidad.
5. **Reportes** comunican el estado para decidir.
6. **Integración** mantiene coherencia entre piezas, personas y entregables.
7. **Cierre y retrospectiva** convierten la experiencia en aprendizaje transferible.

Si logras explicar esta cadena con tus palabras, ya entendiste la lógica del ramo.

## 15. Qué deberías poder responder en una evaluación oral

Al terminar de estudiar, deberías poder responder con seguridad preguntas como estas:

1. ¿Cómo diferencias alcance del producto y alcance del proyecto?
2. ¿Por qué un cronograma necesita dependencias y no solo tareas?
3. ¿Qué factores ambientales condicionan la planificación?
4. ¿Cuándo conviene un enfoque predictivo, adaptativo o híbrido?
5. ¿Qué vuelve útil a un KPI?
6. ¿Por qué una solicitud de cambio no debe entrar directo al desarrollo?
7. ¿Cómo detectas sobrecarga de recursos?
8. ¿Qué información mínima debe incluir un reporte de estado?
9. ¿Qué riesgos aparecen cuando falla la integración?
10. ¿Por qué el cierre documental agrega valor real al proyecto?

## 16. Errores frecuentes que conviene evitar

1. Confundir proyecto con operación.
2. Llamar "alcance" a una lista de deseos.
3. Presentar un Gantt sin relaciones lógicas entre tareas.
4. Aceptar cambios sin evaluar impacto.
5. Usar indicadores que nadie ocupa para decidir.
6. Reportar solo avances bonitos y ocultar desviaciones.
7. Creer que documentar es un trámite y no parte del cierre.
8. Llegar a la presentación final sin narrativa clara ni datos concretos.

## 17. Mini ejemplo integrador con `Kiran`

### Qué es `Kiran`

Proyecto de software para apoyar un piloto de kits solares con:

1. inventario;
2. tablero;
3. tickets de mantención;
4. reporte de impacto.

### Cómo aplica el ciclo completo del ramo

1. **Planificación**
   - se define el alcance y los cortes del proyecto;
2. **Factores ambientales**
   - se considera conectividad irregular, privacidad y financiamiento;
3. **Metodología**
   - se adopta enfoque híbrido;
4. **Monitoreo**
   - se usan KPI, hitos y tablero;
5. **Cambios**
   - se registran y evalúan antes de aprobar;
6. **Recursos**
   - se controla capacidad del equipo y presupuesto;
7. **Reportes**
   - se informa avance a dirección y patrocinadores;
8. **Integración**
   - se coordinan frontend, backend, nube, calidad e impacto;
9. **Cierre**
   - se documenta, se reflexiona y se presenta el recorrido completo.

## 18. Resumen ultra corto para repaso final

Si te queda poco tiempo antes de una evaluación, recuerda esta secuencia:

1. **Planificar** es definir qué, cómo, con quién, cuándo y con cuánto.
2. **Monitorear** es medir el avance real.
3. **Controlar** es corregir desvíos.
4. **Gestionar cambios** es decidir formalmente antes de modificar el plan.
5. **Gestionar recursos** es cuidar capacidad y viabilidad.
6. **Reportar** es comunicar datos útiles para decidir.
7. **Integrar** es coordinar todas las piezas del proyecto.
8. **Cerrar** es formalizar resultados, documentar y aprender.

## 19. Referencias base del material

Este resumen se nutre principalmente de:

1. Programa de Asignatura `GPY1102 Gestión de Proyectos de Software`.
2. Contenidos AVA de `EA1`, `EA 2` y `EA 3`.
3. Caso de estudio `Windows Vista`.
4. Documentos del caso semestral `Kiran`.
5. Bibliografía citada por la asignatura:
   - PMBOK 6.ª edición.
   - SBOK 4.ª edición.
   - ITIL 4.

---

Si quieres convertir este resumen en rendimiento académico real, estudia así:

1. lee una sección;
2. explícalo con tus palabras;
3. aplica el concepto a `Kiran`;
4. practica una respuesta oral de 30 a 60 segundos por tema.

Ese paso final es importante, porque en este ramo no basta con reconocer conceptos: hay que **defenderlos oralmente con criterio**.
