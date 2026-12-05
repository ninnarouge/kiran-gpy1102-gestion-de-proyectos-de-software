# -*- coding: utf-8 -*-
"""Copia el Word v2.1 (formato intacto) y reemplaza prosa por versión alto nivel resumida."""
from __future__ import annotations

import shutil
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

SRC = Path(r"e:\DOWNLOADS\2.2.2-Gestion-de-cambios-Kiran v2.1.docx")
OUT_REPO = Path(__file__).resolve().parents[1] / "2.2.2-Gestion-de-cambios-Kiran v2.1-resumen.docx"
OUT_DL = Path(r"e:\DOWNLOADS\2.2.2-Gestion-de-cambios-Kiran v2.1-resumen.docx")


def set_text(paragraph: Paragraph, text: str) -> None:
    """Reemplaza el texto conservando el primer run (fuente/estilo)."""
    if not paragraph.runs:
        paragraph.add_run(text)
        return
    paragraph.runs[0].text = text
    for run in paragraph.runs[1:]:
        run.text = ""


# Índice de párrafo -> texto nuevo (mismo orden estructural del v2.1).
# Tablas y títulos de sección se dejan; solo se acorta la prosa.
REPLACEMENTS: dict[int, str] = {
    3: "Actividad 2.2.2 - Indicador de logro 2.2  ·  Versión resumida (mismo contenido, lectura alto nivel)",
    # Intro
    7: (
        "Kiran es la plataforma del piloto (no instala paneles): inventario de kits, tablero operativo, "
        "tickets de mantención y reporte de impacto. Ventana: 14 sep - 9 dic 2026. "
        "Techo de partida: US$ 20.700. Contingencia 12 %: reserva de plata solo con razón escrita "
        "(no es un segundo techo libre). Cortes: 19 oct (inventario), 9 nov (tablero), "
        "4 dic (tickets + pruebas + reporte), 5-9 dic (cierre, sin construir)."
    ),
    8: (
        "Equipo (cuatro roles, sin ampliar): Giannina Guerrero - dirección y frontend; "
        "Nicolás Barra - backend; Ari Araya - nube y gasto; Skarlett Tropan - calidad. "
        "Un cambio no se “absorbe” contratando a alguien más."
    ),
    9: (
        "Indicador 2.2: gestionar el cambio sin que el plan deje de describir el compromiso real "
        "(evitar dos verdades: el código vs el plan). Procedimiento único para seis cambios (C-01…C-06): "
        "identificar -> ¿amerita? -> informar/registrar -> evaluar impacto, costo, tiempo, factibilidad y riesgo -> "
        "aprobar / rechazar / medida factible -> implementar con responsable y plazo -> seguimiento. "
        "Lo no factible se cierra; no se fuerza."
    ),
    10: (
        "Prioridad ≠ insistencia del pedido. Prioriza: valor para los cortes ya comprometidos + urgencia "
        "(qué corte se rompe si espera / si entra). Empate en el mismo cuadrante -> desempata el costo. "
        "Seguimiento con Project Libre, Trello y Excel ya definidos (sin tablero nuevo)."
    ),
    11: (
        "Regla anti-Windows Vista (acumular features sin cupo): C-05 y C-06 no suman encima de foto, "
        "segundo inventario y servicio externo. Compiten por WIP ≤ 2 (WIP = Work In Progress: tarjetas "
        "abiertas a la vez por persona). Si entra uno, sale una historia equivalente. "
        "C-05b trae caja nueva (Gemini + Google Cloud): hay que reasignar, abrir contingencia con acta "
        "o redimensionar el techo. Lakehouse enterprise, especialista agéntico externo o IA de flota: "
        "fuera de esta ventana. Datalake (depósito de datos del piloto): base de información a cargo de "
        "Nicolás y Ari - mínimo usable con C-05b; completo solo con CC (control de cambios)."
    ),
    # §1
    13: (
        "Identificar ≠ comprometer. Registrar evita que el cambio entre por conversación y evita "
        "tratar como cambio lo que no altera el proyecto. Entran requisitos, capacidad o presupuesto "
        "posibles en Kiran. No entra ampliar el rubro a instalar paneles (otro proyecto)."
    ),
    14: (
        "Las seis situaciones ameritan registro porque, en los términos pedidos, mueven alcance, plazo, "
        "costo o asignación. La “contraparte del caso” es parte interesada; no suma gente al equipo."
    ),
    18: (
        "C-01 (ejemplo): pide prioridad + archivo de evidencia en el ticket. El ticket sigue siendo de "
        "mantención; lo nuevo es dato + archivo. Ejemplo = tipo de solicitud típica, no un hecho ya ocurrido."
    ),
    19: (
        "C-02: segundo punto de inventario en la misma fecha del 19 oct. Si entra, el alcance pasa de "
        "un inventario validado a dos y el corte del plan deja de ser el comprometido."
    ),
    20: (
        "C-03: servicio externo de pago para el reporte del 4 dic. El objetivo (reporte) no cambia; "
        "cambia el medio y aparece gasto no comprometido (puede tocar el techo)."
    ),
    21: (
        "C-04: cambio de capacidad, no de plantilla. Reglas ya vigentes: máx. 2 tarjetas/persona y "
        "bloqueo > 5 días -> resolver o reasignar. Si se reasigna solo en Trello y no en el registro, "
        "el plan miente -> por eso entra como cambio (aunque no agregue función)."
    ),
    22: (
        "C-05 (ejemplo IA de soporte): chatbot FAQ + canal que escala a ticket/persona, para bajar "
        "carga de soporte contratado. Prioridad: UI/UX clara (con C-06) en zona compleja. "
        "No es app ciudadana ni reemplazo total del técnico. Monitoreo/alertas/IA de flota = fases futuras "
        "(identificadas, no construidas). Ahora solo fase 1. Datalake mínimo con Nicolás/Ari + GCloud/ADK; "
        "protección de datos: minimización, roles, alineación ISO/IEC 27701 (estándar de privacidad). "
        "Sin bases de hogares ni PII innecesaria en modelos externos (PII = datos personales identificables)."
    ),
    23: (
        "C-06 ≠ C-01b. C-01b = prioridad + nota en el modelo del ticket. C-06 = cola/filtro en la UI "
        "para ver qué atender primero sin WhatsApp. Sin dato de prioridad, la cola no tiene criterio; "
        "sin cola, el dato queda escondido en el formulario."
    ),
    25: (
        "No entra al registro: consultas que no mueven el corte; redacción menor ya cubierta; exploración "
        "de herramientas; instalar paneles; “IA en producción” o datalake corporativo sin CC; "
        "ranking automático sin aprobación; lakehouse con ETL/BI dedicado. Eso es solicitud nueva "
        "(C-05 amplio o futuro rechazado), no ajuste silencioso de una historia."
    ),
    # §2
    27: (
        "Cada cambio se mira en cronograma, alcance, costo y calidad (+ / −). Techo de partida US$ 20.700. "
        "Si aparecen partidas nuevas (Gemini/GCloud en C-05b), hay que decir: ¿reasignar?, ¿contingencia "
        "con acta?, ¿techo redimensionado? No se oculta el costo con “el equipo ya está pagado”."
    ),
    29: (
        "C-01 completo toca modelo, UI y almacenamiento de archivo (Nicolás / Giannina / Ari). "
        "Sumar foto sin sacar historia desplaza pruebas o reporte a la semana de cierre (5-9 dic), "
        "que no construye. Atraso > 3 días -> la semana siguiente no absorbe resto."
    ),
    30: (
        "+ : ordenar tickets y dejar evidencia. Eso cabe en prioridad + nota de texto (sin archivo). "
        "− foto: más líneas, riesgo en defectos (O1) y gasto de storage no comprometido. "
        "Desvío quincenal > 10 % -> detener ese gasto (E4)."
    ),
    31: (
        "Formulación completa: no factible en corte/techo. Se registra y no se aprueba así. "
        "La medida factible (sin archivo) se decide en §3."
    ),
    33: (
        "19 oct = un inventario validado, no dos. Segundo punto duplica validación y condiciona el "
        "tablero del 9 nov. No es “atraso ≤ 3 días con causa”: es otra carga."
    ),
    34: (
        "+ : más cobertura de kits. − : perder el corte confiable; calidad peor (puntaje < 4 -> reabrir); "
        "horas del mismo techo a costa de lo ya comprometido. No factible para 19 oct ni para preparar 9 nov."
    ),
    36: (
        "Reporte ya está en el 4 dic. Cambiar el medio = gasto no comprometido. Sin monto ni razón escrita "
        "no se abre la contingencia 12 %. Si desvío > 10 %, se detiene el gasto -> el reporte puede quedar fuera."
    ),
    37: (
        "+ : aligerar redacción. − : dependencia externa en semana de cierre; el reporte debe salir del "
        "producto bajo calidad de Skarlett. Amerita registro; no factible."
    ),
    39: (
        "El cambio es ejecutar la regla de capacidad en silencio (mueve trabajo, PL/Excel quedan falsos). "
        "El producto no crece; crece el desajuste plan-ejecución (lo que 2.2 prohíbe)."
    ),
    40: (
        "+ de tratarlo como CC: reasignación con responsable, causa y efecto en fechas. "
        "− mala reasignación: romper revisión 80 % (Nicolás) o calidad semanal (Skarlett). "
        "Costo $0. Factible como regla; no como contratar a otra persona."
    ),
    42: (
        "Dueños técnicos datos/IA: Nicolás + Ari -> Google Cloud, ADK (Agent Development Kit: kit para "
        "armar agentes/chatbot) y datalake mínimo usable (sin PII de más). Sin perfil externo. "
        "Giannina: CC + UI. Skarlett: calidad FAQ. Lakehouse pesado = CC + techo (p. ej. Escenario C)."
    ),
    43: (
        "+ fase 1: menos consultas repetidas; FAQ o escalamiento a ticket/persona; UI clara. "
        "− formulación completa (reemplazo total / app ciudadana / monitoreo total ya): scope creep y gasto. "
        "Fase 1 no cambia estados, no cierra sola, no alerta flota ni escribe reporte a donantes. "
        "Indicadores: E1, E4, E5; O1, O4, O6 (contención FAQ % y escalamiento)."
    ),
    44: (
        "Hoja de ruta (solo identificación): (1) soporte + UI/UX ahora; (2) tickets -> casos internos/trazas; "
        "(3) monitoreo/alertas/IA de equipos - post piloto o CC nuevo. No se fecha ni se construye 2-3 aquí."
    ),
    46: "C-06 toca UI del tablero (+ filtros backend si hace falta). Giannina. Sin estados nuevos del kit. Sin app ciudadana.",
    47: (
        "+ : menos soporte informal. − : presión al 9 nov y más líneas -> riesgo O1/E1. "
        "Orden: C-06 (cola usable) antes que chatbot fase 1."
    ),
    49: (
        "Efecto conjunto: foto + 2.º inventario + servicio externo + lakehouse + copiloto “todo en uno” "
        "caen sobre los mismos cortes, techo y 4 roles / WIP 2. Máximo sano: medida reducida C-01 + regla C-04; "
        "C-05 fase 1 y C-06 solo si reemplazan historia. Datalake completo (ingesta, catálogo, ETL, BI) "
        "fuera del 100 % de la EDT del piloto (EDT = desglose del trabajo autorizado). "
        "Línea base de datos = app + export del 4 dic. Depósito mínimo de logs agregados sin PII: "
        "condicionado, dentro de hosting variable, sin competir con C-06. "
        "Lección Vista: no acumular superficie sin capacidad de integración y prueba. "
        "Datalake sigue siendo base de información (Nicolás/Ari); mínimo ahora, lakehouse con CC."
    ),
    # §3
    56: (
        "Solución ≠ pedido literal. Es decisión alineada a los 4 cortes y al techo. "
        "Si no es factible -> medida factible o cierre. No se retuerce el objetivo para que el pedido quepa."
    ),
    58: (
        "C-01 se parte: foto/archivo -> cerrada. Medida factible C-01b: prioridad alta/media/baja + nota texto "
        "(sin archivo, sin gasto nuevo). Entra al 4 dic solo si sale una historia equivalente del sprint. "
        "Lista del 80 % = ya reemplazada. Si no cabe en WIP 2 -> también se cierra."
    ),
    59: (
        "C-02: sin versión reducida que quepa el 19 oct. No implementar en esta ventana. Queda identificado "
        "(prioridad media), sin pasos de construcción. Reevaluar solo con capacidad real al cierre de sprint."
    ),
    60: (
        "C-03: cerrado. Reporte con medios del equipo. Sin servicio, sin monto, sin abrir contingencia. "
        "Techo permanece US$ 20.700 (salvo decisión explícita de Escenario C por C-05b)."
    ),
    61: (
        "C-04: aprobada como regla. Bloqueo > 5 días -> Giannina resuelve o reasigna entre los 4 roles; "
        "si mueve fecha en Project Libre, queda con causa. Si no se puede sin romper 80 %/calidad -> backlog; "
        "atraso hito > 3 días -> semana siguiente sin trabajo nuevo."
    ),
    62: (
        "C-05 por fases. Fase 1 (FAQ + canal + UI clara): condicionada a C-06, WIP 2, tope API en Excel, "
        "FAQ curado; el bot no cierra/cambia estados solo. Fase 2 (más FAQ, enrutamiento, trazas internas): "
        "post 4 dic o CC nuevo. Fase 3 (monitoreo/alertas IA, app ciudadana, reemplazo total, modelo propio): "
        "rechazada sep-dic 2026. Financiamiento: Escenario C recomendado (techo US$ 21.200), B (contingencia "
        "con acta) o rechazo - no construir “en silencio” contra 20.700. Técnicos GCloud/ADK/datalake: "
        "Nicolás + Ari."
    ),
    63: (
        "C-06 condicionada: cola/filtros al 9 nov, sin ML. Prerrequisito de C-05b. Si no cabe en WIP, no entra."
    ),
    65: (
        "Priorización: importancia (impacto en objetivos/techo) × urgencia (corte que se pierde si espera). "
        "Urgir la decisión ≠ urgir la construcción. Cerrar C-02 es urgente; construir el 2.º punto no."
    ),
    68: (
        "Dentro del cuadrante planificable, desempata el costo. Se planifica C-01b (horas del corte de tickets, "
        "sin tocar techo) y no la construcción de C-02 (horas que el inventario no tiene). "
        "Beneficio C-01b solo vale si pruebas y reporte siguen en el 4 dic. Beneficio C-03 no paga el techo "
        "ni la dependencia en cierre."
    ),
    72: (
        "Estados del registro: Cerrado = ciclo terminado (C-01a archivo, C-03, C-05a amplio). "
        "Abierto = decisión tomada, construcción aún no. En curso = solo cuando la tarjeta entra a Comprometido "
        "tras sacar la historia equivalente. C-05b y C-06: abiertas condicionadas."
    ),
    # §4
    74: (
        "El plan une identificación, solución y plazo. Aprobado sin actualizar alcance/PL/Trello = "
        "implementado solo en el sistema (falla 2.2). Toda decisión de Tabla 6 tiene efecto documental, "
        "también cuando la decisión es no construir."
    ),
    78: (
        "C-05b/C-06 no son gratis. C-06 ≈ 4-7 pd (persona-día = un día de una persona). "
        "C-05b caja nueva Gemini+GCloud ≈ US$ 200-340 (propuesta 200 / máx. 340) + ~13-22 pd entre ambos. "
        "No financiar vaciando soporte local (~US$ 760 variable): el bot baja carga, no elimina al técnico. "
        "Tres escenarios; se recomienda redimensionar techo."
    ),
    80: "Tres escenarios de financiamiento (transparencia exigida por la actividad):",
    81: (
        "A - Absorber: techo US$ 20.700; se resta US$ 200-340 de soporte/holgura. Riesgo: faltar soporte "
        "humano en zona compleja. Solo si contención FAQ es alta desde el inicio."
    ),
    82: (
        "B - Contingencia con acta: parte de US$ 1.890 (12 %). Techo nominal 20.700; baja reserva de terreno. "
        "Exige razón escrita + riesgo en registro."
    ),
    83: (
        "C - Redimensionar techo (recomendado): US$ 20.700 -> US$ 21.200 (+500) para Gemini/GCloud/colchón "
        "sin vaciar soporte. C-05b solo con esa ampliación (o B con acta). Sin decisión -> no construir en silencio."
    ),
    85: (
        "Medición (A/B/C): línea base de soporte post 9 nov y pre-chatbot vs gasto real Gemini+GCloud. "
        "Si IA > ahorro dos revisiones seguidas -> pausar chatbot o nuevo CC."
    ),
    87: (
        "CAPEX (aquí) = puesta en marcha del cambio en la ventana (UI, integración, deploy, FAQ). "
        "OPEX = operación recurrente (tokens Gemini, hosting/logs, soporte humano que sigue). "
        "En cloud casi todo es OPEX contable; igual separamos “arranque del cambio” vs “cuenta mes a mes” "
        "para no vender el bot como gasto único ni esconder la factura API."
    ),
    89: (
        "Mensaje a dirección: Escenario C autoriza CAPEX de arranque (HH ya en plan + setup) y OPEX acotado "
        "Gemini/GCloud, medido cada 2 semanas. Ahorro de soporte informal se comprueba con línea base, "
        "no se promete fijo. Fases posteriores = CAPEX/OPEX nuevos + CC. Ejecutan Nicolás y Ari."
    ),
    92: (
        "Plazos = cortes del proyecto. Sin hito extra entre cortes. 5-9 dic = cierre/entrega, no construcción."
    ),
    98: (
        "Orden de implementación (si C-01b cumple condición): necesidad -> factibilidad (archivo no / nota sí) -> "
        "riesgo (Tabla 4) -> comunicar en registro/alcance -> construir -> seguir el plan del corte, no solo la UI. "
        "Éxito corto plazo = 4 dic con tickets+pruebas+reporte. Si falla: backlog, reabrir si puntaje < 4. "
        "Adopción = prioridad en el producto + regla C-04 en el plan (no memoria de una persona)."
    ),
    100: (
        "Monitoreo: ¿lo aprobado sigue alineado a cortes y techo? Indicadores en Tablas 12 (E1-E5 estratégicos) "
        "y 13 (O1-O7 operativos) - misma lectura para dirección, contraparte y equipo. Instrumentos: los ya definidos."
    ),
    101: "• Project Libre: fechas de cortes. Si no está ahí, no está en el plan.",
    102: "• Trello: Comprometido / En curso / Bloqueado / Listo. WIP ≤ 2. Bloqueo > 5 días -> C-04.",
    103: "• Excel: cuatro cifras + alerta + decisión. Skarlett actualiza 1×/semana tras contrastar con el tablero real.",
    104: "• O1 defectos = defectos ÷ líneas cambiadas. Meta ≤ 5 y 0 bloqueos. Sin código -> “sin base” (no alerta roja).",
    105: "• O2 reapertura = reabierto ÷ cerrado (desarrollo). Meta < 20 %. No mezclar con tickets de terreno (eso -> O6/E3).",
    106: (
        "• Ari: gasto cada 2 semanas. Desvío > 10 % -> detener gasto no comprometido. "
        "No reescribe el techo ni abre contingencia sola."
    ),
    107: "• Contraparte: puntaje 1-5 por corte. Bajo 4 -> se reabre el corte.",
    108: (
        "C-05/C-06: capa estratégica (E1-E5 por corte/dirección) + operativa (O1-O7 semanal/quincenal). "
        "Operativos alertan antes de romper un corte."
    ),
    110: "Lectura por corte y dirección: ¿acta, línea base, techo y CC siguen vivos?",
    113: (
        "Lectura semanal/quincenal: calidad, operación, chatbot y protección de datos del datalake (C-05d)."
    ),
    115: (
        "O1-O4 = ritmo/calidad del equipo. O5-O7 = datos creíbles + soporte atendible (efecto chatbot). "
        "E1-E3 consolidan cortes/EDT; E4-E5 techo y control de cambios."
    ),
    116: (
        "Medición económica C-05b: (1) línea base ≥1 semana con tablero usable y sin chatbot "
        "(consultas fuera del sistema); (2) Ari lee Gemini+GCloud; Skarlett anota contención FAQ (O6); "
        "(3) sostenible si soporte evitado ≥ gasto IA; si no, dos revisiones -> pausar o nuevo CC. "
        "Sin línea base no se declara ahorro en dólares en el acta."
    ),
    117: (
        "Control: adaptar forma de un cambio ya aprobado -> C-04 o ajuste del corte. "
        "Otro requisito -> solicitud nueva (no esconder). 2.º inventario / archivo / servicio de pago "
        "vuelven a ser C-02 / C-01 / C-03 con la decisión ya tomada."
    ),
    118: (
        "Prioridad del registro: bajo / medio / alto / crítico (≠ cuadrante Tabla 5). "
        "Crítico no salta procedimiento. Aquí ninguno es crítico (nadie autoriza saltar corte/techo). "
        "C-01b alta condicionada; C-02 y C-04 media; cerradas fuera de cola."
    ),
    122: (
        "Versión del registro = este documento. Reabrir C-01a/C-03 sin solicitud nueva = desconocer la decisión. "
        "C-02 reevaluable sin pasos mientras tanto. C-01b -> en curso solo al sacar historia y pasar a Comprometido; "
        "si no, se cierra como C-01a y el 4 dic conserva alcance original."
    ),
    124: (
        "Este documento es la evidencia del análisis en sala. Sin instrumentos nuevos. "
        "Las tablas sostienen la integridad del plan inicial."
    ),
    127: (
        "Misma rutina para solicitudes futuras: identificar -> ¿amerita? -> informar/registrar -> "
        "evaluar impacto/costo/tiempo/riesgo -> medida o cierre -> priorizar (importancia×urgencia; costo desempata) -> "
        "aprobar vs cortes/techo -> responsable+plazo+actualizar plan -> indicadores -> si aparece otro requisito, "
        "se reinicia el procedimiento."
    ),
    128: (
        "Resultado: un solo plan. 19 oct = un inventario. 9 nov sin alcance heredado distinto. "
        "4 dic = tickets+pruebas+reporte, con a lo más un cambio condicionado y reversible. "
        "Cierre no construye lo no alcanzado. Techo no se reescribe para un medio que el equipo puede no pagar "
        "(salvo Escenario C explícito para C-05b)."
    ),
    130: (
        "Proyecto Kiran · Duoc UC Puente Alto · Dirección: Giannina Guerrero · "
        "Ventana 14 sep-9 dic 2026 · Techo partida US$ 20.700 (propuesta C: US$ 21.200 si C-05b). "
        "Versión resumida del análisis 2.2.2 (mismo contenido que v2.1). "
        "Cerradas: C-01a, C-03, C-05a. Abiertas: C-01b, C-02, C-04, C-05b (condicionada), C-06 (condicionada). "
        "Detalle de gasto: Tablas 7b-7d. Indicadores: Tablas 12-13. Registro: Tabla 10."
    ),
}


def main() -> None:
    if not SRC.exists():
        raise SystemExit(f"No está el origen: {SRC}")

    OUT_REPO.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC, OUT_REPO)
    doc = Document(str(OUT_REPO))

    missing = [i for i in REPLACEMENTS if i >= len(doc.paragraphs)]
    if missing:
        raise SystemExit(f"Índices fuera de rango: {missing}")

    for idx, text in REPLACEMENTS.items():
        set_text(doc.paragraphs[idx], text)

    # Recorte ligero de celdas muy largas en Tabla 2 (situaciones) - mantiene columnas/formato.
    # Solo si la celda supera ~420 chars: acortar con puntos clave (opcional, conservador).
    # Dejamos tablas intactas para no perder detalle tabular; la prosa ya resume.

    doc.save(str(OUT_REPO))
    shutil.copy2(OUT_REPO, OUT_DL)

    # Métricas
    orig = Document(str(SRC))
    n_old = sum(len(p.text) for p in orig.paragraphs)
    n_new = sum(len(p.text) for p in Document(str(OUT_REPO)).paragraphs)
    print(f"OK repo: {OUT_REPO}")
    print(f"OK dl:   {OUT_DL}")
    print(f"Chars prosa: {n_old} -> {n_new} ({100 * n_new / n_old:.0f} %)")
    print(f"Párrafos tocados: {len(REPLACEMENTS)} / {len(doc.paragraphs)}")
    print(f"Tablas intactas: {len(doc.tables)}")


if __name__ == "__main__":
    main()
