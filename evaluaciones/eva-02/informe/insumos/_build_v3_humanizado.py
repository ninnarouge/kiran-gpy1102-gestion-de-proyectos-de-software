# -*- coding: utf-8 -*-
"""Construye Word v3 humanizado desde plantilla v2.1 (portada + Tabla 1)."""
from __future__ import annotations

import shutil
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

SRC = Path(r"e:\DOWNLOADS\2.2.2-Gestion-de-cambios-Kiran v2.1.docx")
OUT_REPO = Path(__file__).resolve().parents[1] / "2.2.2-Gestion-cambios-y-recursos-Kiran v3.docx"
OUT_DL = Path(r"e:\DOWNLOADS\2.2.2-Gestion-cambios-y-recursos-Kiran v3.docx")


def set_run_font(run, *, bold=None, size_pt=14, name="Times New Roman"):
    run.bold = bold
    run.font.name = name
    run.font.size = Pt(size_pt)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)


def clear_para(p: Paragraph) -> None:
    for child in list(p._p):
        if child.tag == qn("w:r"):
            p._p.remove(child)


def set_para(p: Paragraph, text: str, *, bold: bool = False, size_pt: int = 14) -> None:
    clear_para(p)
    run = p.add_run(text)
    set_run_font(run, bold=bold, size_pt=size_pt)


def add_para(doc: Document, text: str, *, bold: bool = False, size_pt: int = 14) -> Paragraph:
    p = doc.add_paragraph()
    set_para(p, text, bold=bold, size_pt=size_pt)
    # insert before sectPr if add_paragraph appended after it
    body = doc.element.body
    if body[-1].tag == qn("w:sectPr") and p._element is not body[-2]:
        # python-docx usually inserts before sectPr; leave as is
        pass
    return p


def set_cell(cell, text: str) -> None:
    if not cell.paragraphs:
        cell.text = text
        return
    p0 = cell.paragraphs[0]
    clear_para(p0)
    run = p0.add_run(text)
    set_run_font(run, bold=False, size_pt=11)
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)


def remove_body_after_table1(doc: Document) -> None:
    body = doc.element.body
    children = list(body)
    first_tbl_idx = next(i for i, el in enumerate(children) if el.tag == qn("w:tbl"))
    for el in children[first_tbl_idx + 1 :]:
        if el.tag == qn("w:sectPr"):
            break
        body.remove(el)


def append_table(doc: Document, template_tbl_el, rows: list[list[str]]) -> Table:
    new_tbl = deepcopy(template_tbl_el)
    body = doc.element.body
    sect = body[-1]
    if sect.tag == qn("w:sectPr"):
        sect.addprevious(new_tbl)
    else:
        body.append(new_tbl)
    table = Table(new_tbl, doc)
    while len(table.rows) < len(rows):
        table._tbl.append(deepcopy(table.rows[-1]._tr))
    while len(table.rows) > len(rows):
        table.rows[-1]._tr.getparent().remove(table.rows[-1]._tr)
    real_cols = len(table.rows[0].cells)
    for i, vals in enumerate(rows):
        for j in range(real_cols):
            set_cell(table.rows[i].cells[j], vals[j] if j < len(vals) else "")
    return table


def main() -> None:
    if not SRC.exists():
        raise SystemExit(f"Falta plantilla: {SRC}")

    shutil.copy2(SRC, OUT_REPO)
    doc = Document(str(OUT_REPO))

    # Capturar plantillas de tabla por columnas ANTES de limpiar
    templates: dict[int, object] = {}
    for t in doc.tables:
        ncols = len(t.rows[0].cells)
        if ncols not in templates:
            templates[ncols] = deepcopy(t._tbl)

    if 2 not in templates:
        raise SystemExit("Plantilla sin tabla de 2 columnas")
    if 3 not in templates:
        # fabricar desde 4 o 5 recortando no es trivial; usar 4 y dejar cols vacías
        templates[3] = deepcopy(templates.get(4) or templates.get(5) or next(iter(templates.values())))
    if 4 not in templates:
        templates[4] = deepcopy(templates.get(5) or templates[2])
    if 5 not in templates:
        templates[5] = deepcopy(templates.get(4) or templates[2])

    remove_body_after_table1(doc)

    set_para(
        doc.paragraphs[2],
        "Gestión de cambios y recursos en el proyecto Kiran",
        bold=True,
        size_pt=18,
    )
    set_para(
        doc.paragraphs[3],
        "Actividad 2.2.2 — Indicador 2.2  |  Recursos clase 2.3.1  |  Versión 3 (humanizada e ilustrativa)",
        bold=False,
        size_pt=14,
    )

    def H(text: str) -> None:
        add_para(doc, text, bold=True, size_pt=14)

    def P(text: str) -> None:
        add_para(doc, text, bold=False, size_pt=14)

    def cap(text: str) -> None:
        add_para(doc, text, bold=False, size_pt=12)

    def T(ncols: int, rows: list[list[str]]) -> None:
        # Si pedimos 3 cols pero plantilla tiene 4/5, rellenar solo primeras N
        key = ncols if ncols in templates else min(templates.keys(), key=lambda k: abs(k - ncols))
        tpl = templates[key]
        # Ajustar filas al ancho real de plantilla
        real_ncols = None
        # peek
        tmp = deepcopy(tpl)
        # count cells from XML roughly via temporary attach - use stored
        # We'll pad/truncate vals in append_table using real_cols from cloned table
        # If plantilla tiene más cols que ncols, truncamos contenido a ncols y dejamos resto ""
        append_table(doc, tpl, rows)

    H("Para qué es este documento")
    P(
        "Kiran es la plataforma del piloto: inventario de kits, tablero, tickets y reporte. "
        "No instalamos paneles. Trabajamos del 14 de septiembre al 9 de diciembre de 2026, "
        "con un techo de partida de US$ 20.700. Somos cuatro: Giannina (dirección y pantalla), "
        "Nicolás (datos y backend), Ari (nube y plata) y Skarlett (calidad). El técnico local "
        "no es del equipo de desarrollo, pero si él no carga el estado, el resto del plan se cae."
    )
    P(
        "Idea fuerza: un cambio que se construye y no actualiza el plan deja dos verdades "
        "(el código y el papel). Este documento evita eso. Anti–Windows Vista, en simple: "
        "si vamos sumando «una cosita más» sin sacar otra ni mirar cupo, al final nadie integra. "
        "Por eso, si entra un pedido, sale una historia. Máximo dos tarjetas por persona "
        "(WIP = trabajo a medias que sigue abierto)."
    )
    cap("Tabla 2. Cortes del piloto (lo que no negociamos a la ligera).")
    T(
        3,
        [
            ["Corte", "Fecha", "Compromiso en simple", "", ""],
            ["Inventario", "19 de octubre de 2026", "Un inventario validado (no dos)", "", ""],
            ["Tablero", "9 de noviembre de 2026", "Ver kits y fallas en un solo lugar", "", ""],
            ["Tickets y reporte", "4 de diciembre de 2026", "Tickets con prueba + primer reporte", "", ""],
            ["Cierre", "5 al 9 de diciembre de 2026", "Entregar; no construir lo que faltó", "", ""],
        ],
    )

    H("Cómo decidimos un cambio")
    P(
        "No priorizamos por insistencia del pedido. Priorizamos por qué corte se rompe si el "
        "cambio espera y qué corte se rompe si el cambio entra. Si dos pedidos empatan, desempata el costo."
    )
    cap("Tabla 3. Flujo del procedimiento (seis pasos).")
    T(
        3,
        [
            ["Paso", "En simple", "Qué hacemos", "", ""],
            ["1", "¿Es de verdad un cambio?", "Si mueve alcance, fecha, plata o gente → sí", "", ""],
            ["2", "Anotarlo", "Entra al registro (no por WhatsApp)", "", ""],
            ["3", "Mirar impacto", "Cortes, esfuerzo, techo, calidad", "", ""],
            ["4", "Decidir", "Sí / No / Sí pero condicionado / versión chica", "", ""],
            ["5", "Actualizar el plan", "Alcance, Project Libre, Trello, Excel", "", ""],
            ["6", "Mirar indicadores", "Si se rompe un número, pausamos o reabrimos", "", ""],
        ],
    )

    H("Los pedidos del caso")
    P(
        "Usamos códigos por familia (más claros que una sola lista C-01…C-06). "
        "Cada fila sigue el mismo patrón: pedido → si entra crudo → decisión → qué miramos. "
        "Al final hay una leyenda hacia los códigos antiguos."
    )
    cap("Tabla 4. Pedidos de requisito, inventario, reporte y capacidad.")
    T(
        5,
        [
            ["Código", "Pedido (en simple)", "Si entra crudo", "Decisión", "Miramos"],
            [
                "REQ-01a",
                "Ticket con foto de evidencia",
                "Gasta almacenamiento y empuja el 4 dic",
                "No (cerrado)",
                "—",
            ],
            [
                "REQ-01b",
                "Prioridad + nota de texto en el ticket",
                "Mejora el orden sin archivo",
                "Sí condicionado (sale otra historia; WIP 2)",
                "O1, E1",
            ],
            [
                "INV-01",
                "Segundo punto de inventario el 19 oct",
                "Rompe «un inventario validado»",
                "No en esta ventana",
                "E1, E3",
            ],
            [
                "REP-01",
                "Servicio de pago para armar el reporte",
                "Gasto no comprometido en semana de cierre",
                "No (cerrado)",
                "E4",
            ],
            [
                "CAP-01",
                "Reasignar trabajo cuando hay bloqueo largo",
                "Si se hace en silencio, el plan miente",
                "Sí como regla (>5 días en Bloqueado → Giannina)",
                "O4",
            ],
        ],
    )
    cap("Tabla 5. Pedidos de soporte, tablero y datos.")
    T(
        5,
        [
            ["Código", "Pedido (en simple)", "Si entra crudo", "Decisión", "Miramos"],
            [
                "UX-01",
                "Cola o filtros: qué atender primero sin WhatsApp",
                "Presión de esfuerzo hacia el 9 nov",
                "Sí condicionado; antes que el chatbot",
                "O6, O4",
            ],
            [
                "SOP-01b",
                "Chat FAQ + canal que escala a persona",
                "Caja nueva (Gemini/GCloud) + esfuerzo",
                "Sí por fases, post tablero usable; tope API",
                "O6, E4",
            ],
            [
                "SOP-01a",
                "App ciudadana / reemplazo total / IA de flota",
                "Abre un segundo producto",
                "No ahora (futuro identificado)",
                "—",
            ],
            [
                "DAT-01",
                "Datalake mínimo usable (sin PII de más)",
                "Un lakehouse completo come el techo",
                "Mínimo condicionado (roles, minimización, ISO/IEC 27701)",
                "O7, E4",
            ],
        ],
    )
    P(
        "Orden si hay cupo: CAP-01 (siempre vigente) → UX-01 → SOP-01b (con DAT-01 mínimo). "
        "REQ-01b solo si cabe en el sprint del 4 de diciembre. "
        "Nicolás y Ari sostienen Google Cloud, ADK (kit para armar el chat) y DAT-01."
    )

    H("Antes y después (soporte)")
    cap("Tabla 6. Cómo se siente el día a día si el plan se cumple.")
    T(
        3,
        [
            ["Momento", "Antes (dolor)", "Después (si UX-01 + SOP-01b caben)", "", ""],
            [
                "Elegir qué kit mirar",
                "WhatsApp: «¿cuál va primero?»",
                "Cola o filtro en el tablero",
                "",
                "",
            ],
            [
                "Pregunta repetida",
                "Soporte humano responde lo mismo otra vez",
                "FAQ del chat; si no alcanza, escala a ticket/persona",
                "",
                "",
            ],
            [
                "Dato del hogar",
                "Riesgo de subir de más a un modelo externo",
                "DAT-01 mínimo: menos dato, con roles; sin bases en el repo",
                "",
                "",
            ],
        ],
    )

    H("Registro: qué entra y qué no")
    cap("Tabla 7. Registro de administración de cambios (códigos nuevos).")
    T(
        4,
        [
            ["Código", "Estado", "Dueño", "En una frase", ""],
            ["REQ-01a", "Cerrado", "Giannina", "Sin foto en esta ventana", ""],
            ["REQ-01b", "Abierto condicionado", "Nicolás", "Prioridad + nota si sale otra historia", ""],
            ["INV-01", "Abierto sin construir", "Giannina", "Identificado; no se implementa al 19 oct", ""],
            ["REP-01", "Cerrado", "Giannina", "El reporte lo hace el equipo", ""],
            ["CAP-01", "Aprobado (regla)", "Giannina", "WIP 2 y bloqueo >5 días con registro", ""],
            ["UX-01", "Abierto condicionado", "Giannina", "Cola o filtros hacia el 9 nov", ""],
            ["SOP-01b", "Abierto condicionado", "Nicolás", "FAQ + canal; GCloud/ADK con Ari", ""],
            ["SOP-01a", "Cerrado (esta ventana)", "Giannina", "Futuro identificado, no construir ahora", ""],
            ["DAT-01", "Abierto condicionado", "Nicolás + Ari", "Depósito mínimo; sin hogares en prompts", ""],
        ],
    )

    H("Plata del cambio (SOP-01b y UX-01)")
    P(
        "En simple: la cola (UX-01) se paga casi solo con horas nuestras (unos 4 a 7 días-persona). "
        "El chatbot trae cuenta nueva de Gemini y Google Cloud: orden de US$ 200 a 340 "
        "(propuesta de trabajo 200; máximo 340), con tope de API propuesto en US$ 120. "
        "La contingencia del 12 % no es «plata libre»: solo se abre con razón escrita."
    )
    cap("Tabla 8. Tres escenarios de financiamiento (el equipo recomienda C).")
    T(
        4,
        [
            ["Escenario", "Techo", "De dónde sale", "Cuándo usarlo", ""],
            [
                "A. Absorber",
                "US$ 20.700",
                "Se resta de soporte u holgura variable",
                "Solo si la contención del FAQ es alta desde el inicio",
                "",
            ],
            [
                "B. Contingencia",
                "US$ 20.700",
                "Parte de los US$ 1.890 (12 %) con acta",
                "Si dirección no amplía techo pero autoriza el riesgo",
                "",
            ],
            [
                "C. Redimensionar (recomendado)",
                "US$ 21.200 (+500)",
                "Ampliar techo autorizado",
                "Para no vaciar soporte humano en zona compleja",
                "",
            ],
        ],
    )
    P(
        "Arranque vs cuenta del mes: el arranque (CAPEX aquí) es diseñar e integrar "
        "(horas del equipo + setup). La cuenta del mes (OPEX) son tokens Gemini, hosting/logs "
        "y el soporte humano que sigue existiendo. Medimos una semana de consultas después del "
        "9 de noviembre y antes del bot; si la IA gasta más que el soporte que ahorra en dos "
        "revisiones seguidas, pausamos el chatbot o abrimos un control de cambios nuevo."
    )
    cap("Tabla 9. Desglose de orden de magnitud (no es cotización adjudicada).")
    T(
        5,
        [
            ["Rubro", "Tipo", "US$ propuesto", "US$ máximo", "Notas"],
            ["API Gemini (Flash-Lite / Flash)", "Variable nuevo", "60", "120", "Ari pone tope en Excel"],
            [
                "Google Cloud (chat, logs, DAT-01 mínimo)",
                "Variable nuevo",
                "60",
                "100",
                "Sin lakehouse enterprise",
            ],
            ["Colchón de uso / cuotas", "Variable", "80", "120", "Evita sorpresa de factura"],
            ["Esfuerzo UX-01 + SOP-01b", "Horas equipo", "0 caja", "—", "13 a 22 días-persona con reemplazo"],
        ],
    )

    H("Cómo cuidamos los recursos (clase 2.3.1)")
    P(
        "La gestión de recursos es usar con criterio lo que ya tenemos: personas, plata y herramientas. "
        "En software eso es el motor. Metáfora de la clase: como un director de orquesta — "
        "quién entra, cuándo se detiene, sin saturar a nadie."
    )
    cap("Tabla 10. Tipos de recursos en Kiran (lectura simple de RBS).")
    T(
        4,
        [
            ["Tipo", "En Kiran", "Límite que duele", "Quién cuida", ""],
            [
                "Personas",
                "4 roles + técnico local a media jornada",
                "WIP ≤ 2; no quinto perfil improvisado",
                "Giannina (CAP-01)",
                "",
            ],
            [
                "Plata",
                "Techo 20.700 (21.200 si Escenario C); contingencia 12 % con acta",
                "Desvío >10 % → freno (E4)",
                "Ari",
                "",
            ],
            [
                "Herramientas",
                "GCloud, Gemini, ADK, Trello, Project Libre, Excel, DAT-01",
                "Sin GPU ni lakehouse completo ahora",
                "Nicolás + Ari",
                "",
            ],
        ],
    )
    cap("Tabla 11. Asignación, control y optimización.")
    T(
        3,
        [
            ["Práctica", "Cómo se siente en el equipo", "Si se rompe", "", ""],
            [
                "Asignación por rol",
                "Cada frente tiene dueño; nube/datos: Nicolás y Ari",
                "No inventamos un quinto perfil sin CC",
                "",
                "",
            ],
            [
                "Límite WIP",
                "Máximo dos tarjetas abiertas por persona; el sprint compromete ~80 %",
                "Si entra UX-01 o SOP-01b, sale otra historia",
                "",
                "",
            ],
            [
                "Control de plata",
                "Ari mira la factura cada dos semanas",
                "Se pausa gasto no comprometido (por ejemplo el chatbot)",
                "",
                "",
            ],
            [
                "Optimizar",
                "Fasear, reemplazar historias, no acumular «una más»",
                "Volver al registro; lección anti-Vista",
                "",
                "",
            ],
        ],
    )

    H("Cómo sabemos si vamos bien")
    P(
        "Los indicadores están en tablas para que dirección, contraparte y el equipo lean lo mismo. "
        "Primero los estratégicos (por corte); después los operativos (semana o quincena)."
    )
    cap("Tabla 12. Indicadores estratégicos (E1–E5).")
    T(
        4,
        [
            ["Id", "En simple", "Meta / freno", "Dueño", ""],
            ["E1", "¿Llegamos a los cortes?", "4/4 o causa si atraso ≤3 días", "Giannina", ""],
            ["E2", "¿El plan y lo real coinciden?", "100 % ruta crítica sin desvío silencioso", "Giannina / Nicolás", ""],
            ["E3", "¿El alcance se puede demostrar?", "Evidencia al cerrar cada corte", "Dueño del paquete", ""],
            ["E4", "¿La plata sigue en el techo?", "Freno si desvío >10 %", "Ari", ""],
            ["E5", "¿Los cambios pasaron por registro?", "0 construcción sin registro", "Giannina", ""],
        ],
    )
    cap("Tabla 13. Indicadores operativos (O1–O7).")
    T(
        4,
        [
            ["Id", "En simple", "Meta / freno", "Dueño", ""],
            ["O1", "¿El código nuevo sale limpio?", "≤5 defectos; 0 bloqueos", "Skarlett / Nicolás", ""],
            ["O2", "¿Reabrimos mucho lo cerrado?", "<20 % (solo desarrollo)", "Skarlett", ""],
            ["O3", "¿Cumplimos el sprint?", "≥80 %", "Giannina", ""],
            ["O4", "¿Hay demasiadas tarjetas a medias?", "≤2/persona; >5 días → CAP-01", "Giannina", ""],
            ["O5", "¿Los kits tienen estado creíble?", "Meta del inventario", "Dueño inventario", ""],
            ["O6", "¿Bajan WhatsApp y el FAQ contiene?", "Mejora post 9 nov; si no, no hay fase 2", "Giannina / Nicolás", ""],
            ["O7", "¿Terreno y datos cuidan privacidad?", "Puntaje ≥4; DAT-01 sin PII de más", "Giannina / Ari", ""],
        ],
    )

    H("Preguntas que este plan responde")
    cap("Tabla 14. Decisiones que se sostienen.")
    T(
        2,
        [
            ["Pregunta", "Respuesta"],
            ["¿Qué se acepta?", "CAP-01; REQ-01b, UX-01, SOP-01b y DAT-01 condicionados."],
            [
                "¿Qué se rechaza ahora?",
                "REQ-01a, REP-01, INV-01 en esta ventana, SOP-01a y lakehouse completo.",
            ],
            [
                "¿Qué no se toca a la ligera?",
                "Fechas de corte, cuatro roles, contingencia sin acta; techo solo con Escenario C explícito.",
            ],
            [
                "¿Cómo se gestionan los recursos?",
                "Personas, plata y herramientas con WIP, dueños, E4/O4 y faseo (Tablas 10–11).",
            ],
        ],
    )

    H("Leyenda: códigos antiguos → nuevos")
    cap("Tabla 15. Correspondencia con el registro C-01…C-06.")
    T(
        2,
        [
            ["Antes", "Ahora"],
            ["C-01a", "REQ-01a"],
            ["C-01b", "REQ-01b"],
            ["C-02", "INV-01"],
            ["C-03", "REP-01"],
            ["C-04", "CAP-01"],
            ["C-05a", "SOP-01a"],
            ["C-05b", "SOP-01b"],
            ["C-05d", "DAT-01"],
            ["C-06", "UX-01"],
        ],
    )

    H("Glosario corto")
    cap("Tabla 16. Palabras técnicas en simple.")
    T(
        2,
        [
            ["Término", "En simple"],
            ["CC", "Control de cambios: pedir permiso formal antes de mover el plan"],
            ["WIP", "Trabajo a medias abierto; aquí máximo 2 por persona"],
            ["EDT", "Árbol de todo el trabajo autorizado del piloto"],
            ["Techo", "Tope de plata del piloto"],
            ["Contingencia 12 %", "Reserva solo con razón escrita"],
            ["CAPEX / OPEX", "Arranque del cambio vs cuenta que sigue mes a mes"],
            ["PII", "Dato que identifica a una persona u hogar"],
            ["RBS", "Árbol de recursos: quién, qué y cuánto"],
            ["ADK", "Kit de Google para armar el agente o chat"],
            ["ISO/IEC 27701", "Referencia de privacidad; no inventamos una ley local"],
        ],
    )

    H("Cierre del registro")
    P(
        "Proyecto Kiran · Duoc UC, sede Puente Alto · Dirección: Giannina Guerrero · "
        "Ventana 14 sep–9 dic 2026 · Techo de partida US$ 20.700 (propuesta Escenario C: US$ 21.200). "
        "Versión 3 humanizada: mismos hechos que el análisis previo, códigos por familia, "
        "recursos de la clase 2.3.1 e indicadores en tablas ilustrativas. "
        "Este documento es la versión vigente de lectura alto nivel para sala y oral."
    )

    # Mover párrafos huérfanos después de sectPr si los hay
    body = doc.element.body
    sect = None
    for el in list(body):
        if el.tag == qn("w:sectPr"):
            sect = el
            break
    if sect is not None:
        for el in list(body):
            if el is sect:
                continue
            # if element appears after sectPr, move before
            # python-docx add_paragraph inserts before sectPr normally

    doc.save(str(OUT_REPO))
    shutil.copy2(OUT_REPO, OUT_DL)
    d2 = Document(str(OUT_REPO))
    print(f"OK repo: {OUT_REPO}")
    print(f"OK dl:   {OUT_DL}")
    print(f"paras={len(d2.paragraphs)} tables={len(d2.tables)}")
    # smoke keys
    blob = "\n".join(p.text for p in d2.paragraphs)
    for k in ["REQ-01b", "SOP-01b", "DAT-01", "UX-01", "Windows Vista", "21.200", "Glosario"]:
        print(("OK" if k in blob else "MISS"), k)


if __name__ == "__main__":
    main()
