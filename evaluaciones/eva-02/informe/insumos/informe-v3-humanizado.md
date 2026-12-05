# Gestión de cambios y recursos — Kiran (v3 humanizado)

**Entregable Word:** `2.2.2-Gestion-cambios-y-recursos-Kiran v3.docx`  
**Códigos:** familia REQ / INV / REP / CAP / SOP / UX / DAT (leyenda a C-01…C-06 al final).

---

## Para qué es este documento

Kiran es la plataforma del piloto: inventario de kits, tablero, tickets y reporte. **No instalamos paneles.**  
Trabajamos del **14 sep al 9 dic 2026**, con un techo de partida de **US$ 20.700**.  
Somos cuatro: Giannina (dirección + pantalla), Nicolás (datos/backend), Ari (nube y plata), Skarlett (calidad). El técnico local no es del equipo de desarrollo, pero **si él no carga el estado, el resto del plan se cae**.

Cortes que no negociamos a la ligera:

| Corte | Fecha | Compromiso en simple |
|-------|-------|----------------------|
| Inventario | 19 oct | Un inventario validado (no dos) |
| Tablero | 9 nov | Ver kits y fallas en un solo lugar |
| Tickets + reporte | 4 dic | Tickets con prueba + primer reporte |
| Cierre | 5–9 dic | Entregar; **no construir** lo que faltó |

**Idea fuerza:** un cambio que se construye y no actualiza el plan deja dos verdades (el código y el papel). Este documento evita eso.

**Anti–Windows Vista (en simple):** si vamos sumando “una cosita más” sin sacar otra ni mirar cupo, al final nadie integra. Por eso: **si entra un pedido, sale una historia**; máximo **2 tarjetas por persona** (WIP = trabajo a medias abierto).

---

## Cómo decidimos un cambio (flujo)

| Paso | En simple | Qué hacemos |
|------|-----------|-------------|
| 1 | ¿Es de verdad un cambio? | Si mueve alcance, fecha, plata o gente → sí |
| 2 | Anotarlo | Entra al registro (no por WhatsApp) |
| 3 | Mirar impacto | Cortes, esfuerzo, techo, calidad |
| 4 | Decidir | Sí / No / Sí pero condicionado / versión chica |
| 5 | Actualizar el plan | Alcance, Project Libre, Trello, Excel |
| 6 | Mirar indicadores | Si se rompe un número, pausamos o reabrimos |

---

## Los pedidos del caso (tarjetas)

Patrón de cada fila: **Pedido → Si entra crudo → Decisión → Qué miramos**.

### Familia requisito / inventario / reporte / capacidad

| Código | Pedido (en simple) | Si entra crudo | Decisión | Miramos |
|--------|--------------------|----------------|----------|---------|
| REQ-01a | Ticket con foto de evidencia | Gasta storage y empuja el 4 dic | **No** (cerrado) | — |
| REQ-01b | Prioridad + nota de texto en el ticket | Mejora el orden sin archivo | **Sí condicionado** (sale otra historia; WIP 2) | O1, E1 |
| INV-01 | Segundo punto de inventario el 19 oct | Rompe “un inventario validado” | **No en esta ventana** | E1, E3 |
| REP-01 | Servicio de pago para armar el reporte | Gasto no comprometido en semana de cierre | **No** (cerrado) | E4 |
| CAP-01 | Reasignar trabajo cuando hay bloqueo largo | Si se hace en silencio, el plan miente | **Sí como regla** (>5 días en Bloqueado → Giannina) | O4 |

### Familia soporte / tablero / datos

| Código | Pedido (en simple) | Si entra crudo | Decisión | Miramos |
|--------|--------------------|----------------|----------|---------|
| UX-01 | Cola o filtros: “qué atender primero” sin WhatsApp | Presión al 9 nov | **Sí condicionado**; **antes** que el chatbot | O6, O4 |
| SOP-01b | Chat FAQ + canal que escala a persona | Caja nueva (Gemini/GCloud) + esfuerzo | **Sí por fases**, post tablero usable; tope API | O6, E4 |
| SOP-01a | App ciudadana / reemplazo total / IA de flota | Segundo producto | **No ahora** (futuro) | — |
| DAT-01 | Datalake mínimo usable (logs/datos sin PII de más) | Si se pide lakehouse completo, come el techo | **Mínimo condicionado** (roles + minimización + ISO/IEC 27701); lakehouse solo con CC nuevo | O7, E4 |

**Orden de construcción si hay cupo:** CAP-01 (siempre) → UX-01 → SOP-01b (+ DAT-01 mínimo). REQ-01b solo si cabe en el sprint del 4 dic.

---

## Qué entra / qué no (registro)

| Código | Estado | Dueño | En una frase |
|--------|--------|-------|--------------|
| REQ-01a | Cerrado | Giannina | Sin foto en esta ventana |
| REQ-01b | Abierto condicionado | Nicolás | Prioridad + nota si sale otra historia |
| INV-01 | Abierto sin construir | Giannina | Identificado; no se implementa al 19 oct |
| REP-01 | Cerrado | Giannina | Reporte lo hace el equipo |
| CAP-01 | Aprobado (regla) | Giannina | WIP 2 y bloqueo >5 días con registro |
| UX-01 | Abierto condicionado | Giannina | Cola/filtros al 9 nov |
| SOP-01b | Abierto condicionado | Nicolás | FAQ+canal; Nicolás+Ari en GCloud/ADK |
| SOP-01a | Cerrado (ventana) | Giannina | Futuro identificado |
| DAT-01 | Abierto condicionado | Nicolás + Ari | Depósito mínimo; sin bases de hogares en prompts |

---

## Plata del cambio (SOP-01b / UX-01)

**En simple:** la cola (UX-01) se paga casi solo con horas nuestras. El chatbot trae **cuenta nueva** de Gemini y Google Cloud (~US$ 200–340 de orden; tope API propuesto US$ 120).

| Escenario | Techo | De dónde sale | Recomendación |
|-----------|-------|---------------|---------------|
| A Absorber | 20.700 | Restar de soporte/holgura | No primera opción (zona compleja) |
| B Contingencia | 20.700 | Parte del 12 % con acta | Aceptable con razón escrita |
| C Redimensionar | **21.200** (+500) | Ampliar techo autorizado | **Recomendado** |

**Arranque vs cuenta del mes:**  
- Arranque (CAPEX aquí) = diseñar e integrar (horas del equipo + setup).  
- Cuenta del mes (OPEX) = tokens Gemini + hosting/logs + soporte humano que **sigue** existiendo.  
Medimos: una semana de baseline de consultas post 9 nov **antes** del bot; si la IA gasta más que el soporte que ahorra (dos revisiones), **pausamos** el chatbot.

---

## Cómo cuidamos los recursos (clase 2.3.1)

| Tipo | En Kiran | Límite que duele |
|------|----------|------------------|
| Personas | 4 roles + técnico local | WIP ≤ 2; no quinto perfil improvisado |
| Plata | Techo + contingencia 12 % cerrada sin acta | Desvío >10 % → freno (E4) |
| Herramientas | GCloud, Gemini, ADK, Trello, Project Libre, Excel; DAT-01 mínimo | Sin GPU ni lakehouse enterprise ahora |

**Asignación:** cada frente con dueño (como roles en una obra).  
**Control:** Trello + Excel + C-04.  
**Optimizar:** no es contratar más; es **fasear**, **reemplazar historias** y no acumular superficie (lección Vista).

---

## Cómo sabemos si vamos bien

### Estratégicos (dirección / por corte)

| Id | En simple | Meta / freno |
|----|-----------|--------------|
| E1 | ¿Llegamos a los cortes? | 4/4 o causa si atraso ≤3 días |
| E2 | ¿El plan y lo real coinciden? | 100 % ruta crítica sin desvío silencioso |
| E3 | ¿El alcance se puede demostrar? | Evidencia por paquete al cerrar corte |
| E4 | ¿La plata sigue en el techo? | Freno si desvío >10 % |
| E5 | ¿Los cambios pasaron por registro? | 0 construcción sin registro |

### Operativos (semana / quincena)

| Id | En simple | Meta / freno |
|----|-----------|--------------|
| O1 | ¿El código nuevo sale limpio? | ≤5 defectos / líneas; 0 bloqueos |
| O2 | ¿Reabrimos mucho lo cerrado? | <20 % |
| O3 | ¿Cumplimos el sprint? | ≥80 % |
| O4 | ¿Hay demasiadas tarjetas a medias? | ≤2/persona; >5 días → CAP-01 |
| O5 | ¿Los kits tienen estado creíble? | Meta del inventario |
| O6 | ¿Bajan WhatsApp y el FAQ contiene? | Mejora post 9 nov; mala contención → no fase 2 |
| O7 | ¿Terreno y datos cuidan privacidad? | Puntaje ≥4; DAT-01 sin PII de más |

---

## Preguntas que este plan responde

| Pregunta | Respuesta |
|----------|-----------|
| ¿Qué se acepta? | CAP-01; REQ-01b, UX-01, SOP-01b y DAT-01 **condicionados** |
| ¿Qué se rechaza ahora? | REQ-01a, REP-01, INV-01 en ventana, SOP-01a, lakehouse completo |
| ¿Qué no se toca a la ligera? | Fechas de corte, 4 roles, contingencia sin acta; techo solo con Escenario C explícito |
| ¿Cómo se gestionan recursos? | Personas/plata/herramientas con WIP, dueños y E4/O4 |

## Leyenda códigos antiguos → nuevos

| Antes | Ahora |
|-------|-------|
| C-01a | REQ-01a |
| C-01b | REQ-01b |
| C-02 | INV-01 |
| C-03 | REP-01 |
| C-04 | CAP-01 |
| C-05a | SOP-01a |
| C-05b | SOP-01b |
| C-05d | DAT-01 |
| C-06 | UX-01 |

## Glosario corto

| Término | En simple |
|---------|-----------|
| CC | Control de cambios: pedir permiso formal antes de mover el plan |
| WIP | Trabajo a medias abierto; aquí máx. 2 por persona |
| EDT | Lista/árbol de todo el trabajo autorizado del piloto |
| Techo | Tope de plata del piloto |
| Contingencia 12 % | Reserva solo con razón escrita |
| CAPEX / OPEX | Arranque del cambio vs cuenta que sigue mes a mes |
| PII | Dato que identifica a una persona/hogar |
| RBS | Árbol de recursos (quién/qué/cuánto) |
| ADK | Kit de Google para armar el agente/chat |
| ISO/IEC 27701 | Referencia de cuidado de privacidad que usamos (sin inventar ley local) |
