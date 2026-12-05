# -*- coding: utf-8 -*-
"""Agrega item 6 (gestion de recursos, clase 2.3.1) al Word v2.1-resumen."""
from __future__ import annotations

import shutil
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "2.2.2-Gestion-de-cambios-Kiran v2.1-resumen.docx"
OUT_DL = Path(r"e:\DOWNLOADS\2.2.2-Gestion-de-cambios-Kiran v2.1-resumen.docx")

MARKER = "6. Gestion de recursos en proyectos de software"
MARKER_OK = "6. Gestión de recursos en proyectos de software"


def set_para(p: Paragraph, text: str, *, bold: bool | None = None) -> None:
    if p.runs:
        p.runs[0].text = text
        if bold is not None:
            p.runs[0].bold = bold
        for r in p.runs[1:]:
            r.text = ""
    else:
        run = p.add_run(text)
        if bold is not None:
            run.bold = bold


def set_cell_text(cell, text: str) -> None:
    if not cell.paragraphs:
        cell.text = text
        return
    p0 = cell.paragraphs[0]
    if p0.runs:
        p0.runs[0].text = text
        for run in p0.runs[1:]:
            run.text = ""
    else:
        p0.text = text
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)


def insert_paragraph_after(paragraph: Paragraph, text: str, *, bold: bool | None = None) -> Paragraph:
    new_p = deepcopy(paragraph._p)
    for child in list(new_p):
        if child.tag == qn("w:r"):
            new_p.remove(child)
    paragraph._p.addnext(new_p)
    new_para = Paragraph(new_p, paragraph._parent)
    run = new_para.add_run(text)
    if paragraph.runs:
        src = paragraph.runs[0]
        if src.font.size:
            run.font.size = src.font.size
        if src.font.name:
            run.font.name = src.font.name
        run.bold = bold if bold is not None else bool(src.bold)
    elif bold is not None:
        run.bold = bold
    return new_para


def clone_table_after(paragraph: Paragraph, template: Table) -> Table:
    new_tbl = deepcopy(template._tbl)
    paragraph._p.addnext(new_tbl)
    return Table(new_tbl, paragraph._parent)


def insert_paragraph_after_table(table: Table, style_para: Paragraph, text: str, *, bold: bool | None = None) -> Paragraph:
    """Inserta un parrafo inmediatamente despues de la tabla (no entre caption y tabla)."""
    new_p = deepcopy(style_para._p)
    for child in list(new_p):
        if child.tag == qn("w:r"):
            new_p.remove(child)
    table._tbl.addnext(new_p)
    new_para = Paragraph(new_p, style_para._parent)
    run = new_para.add_run(text)
    if style_para.runs:
        src = style_para.runs[0]
        if src.font.size:
            run.font.size = src.font.size
        if src.font.name:
            run.font.name = src.font.name
    run.bold = bool(bold) if bold is not None else False
    return new_para


def ensure_rows(table: Table, n: int) -> None:
    while len(table.rows) < n:
        table._tbl.append(deepcopy(table.rows[-1]._tr))
    while len(table.rows) > n:
        table.rows[-1]._tr.getparent().remove(table.rows[-1]._tr)


def fill_table(table: Table, rows: list[list[str]]) -> None:
    ensure_rows(table, len(rows))
    ncols = len(table.rows[0].cells)
    for i, vals in enumerate(rows):
        for j in range(ncols):
            val = vals[j] if j < len(vals) else ""
            set_cell_text(table.rows[i].cells[j], val)


def find_para(doc: Document, startswith: str | None = None, contains: str | None = None) -> Paragraph:
    for p in doc.paragraphs:
        t = p.text or ""
        if startswith is not None and t.startswith(startswith):
            return p
        if contains is not None and contains in t:
            return p
    raise KeyError(startswith or contains)


def main() -> None:
    if not DOCX.exists():
        raise SystemExit(f"No esta: {DOCX}")

    doc = Document(str(DOCX))
    if any((p.text or "").startswith("6. Gestión de recursos") for p in doc.paragraphs):
        print("Item 6 ya existe; solo se copia a Downloads.")
        shutil.copy2(DOCX, OUT_DL)
        return

    # Subtitulo actividad
    try:
        act = find_para(doc, contains="Actividad 2.2.2")
        set_para(
            act,
            "Actividad 2.2.2 — Indicador 2.2  |  Ítem 6: gestión de recursos (clase 2.3.1)  |  "
            "Versión resumida (alto nivel, mismo contenido)",
            bold=False,
        )
    except KeyError:
        pass

    # Puente corto en la intro (tras regla C-05/C-06 / Vista)
    try:
        intro_vista = find_para(doc, contains="anti")
        # prefer the Windows Vista paragraph
        for p in doc.paragraphs:
            if "Windows Vista" in (p.text or "") or "anti" in (p.text or "").lower() and "WIP" in (p.text or ""):
                intro_vista = p
                break
        insert_paragraph_after(
            intro_vista,
            "Este documento también incluye el ítem 6: gestión de recursos en proyectos de software "
            "(clase 2.3.1), aplicada a Kiran. Un cambio aprobado solo es creíble si hay personas, "
            "plata e infraestructura con cupo; por eso el control de cambios y la gestión de recursos "
            "se leen juntos (mismo techo, mismos cuatro roles, mismo WIP).",
            bold=False,
        )
    except KeyError:
        pass

    # Ancla: insertar antes del cierre
    cierre = find_para(doc, startswith="Cierre del registro")
    # Insertamos DESPUES del parrafo anterior a cierre: buscamos el parrafo "Resultado: un solo plan"
    # y agregamos ahi; luego el cierre queda al final. Mejor: insertar justo ANTES de cierre
    # clonando despues del parrafo previo.
    prev = None
    for p in doc.paragraphs:
        if p._p is cierre._p:
            break
        prev = p
    if prev is None:
        raise SystemExit("No se encontro ancla antes del cierre")

    # Template tables: Tabla 3 style ~5 cols (tables[2]), Tabla 11 ~2 cols (tables[15])
    tpl5 = doc.tables[2]  # impacto 5 cols
    tpl3 = doc.tables[3]  # riesgos 3 cols
    tpl2 = doc.tables[15]  # Q&A 2 cols

    cur = insert_paragraph_after(
        prev,
        "6. Gestión de recursos en proyectos de software (aplicada a Kiran)",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Según la clase 2.3.1, la gestión de recursos es usar con criterio lo que el proyecto ya tiene: "
        "equipo humano, costos y materiales (infraestructura, hardware y software). En software, esos "
        "recursos son el motor: mal gestionados, el plan se vuelve ficción aunque el alcance esté escrito. "
        "Metáfora de la clase: el gestor de recursos es como un director de orquesta — sabe cuándo entra "
        "cada rol, cuándo se detiene y cómo hace brillar al equipo sin saturar a nadie.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "6.1. Tipos de recursos en Kiran",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Tres tipos (PMBOK 6 / clase): humanos, financieros y materiales. En Kiran se ordenan también "
        "como RBS (Resource Breakdown Structure = árbol de recursos por tipo, cantidad y disponibilidad). "
        "Estimar recursos no es decir «somos cuatro»: es decir tipo, cantidad y cuándo están disponibles. "
        "El recurso frágil es el técnico local (no full time): si no carga estado, fallan inventario, "
        "tickets y reporte, aunque no sea del equipo de desarrollo.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 14. Tipos de recursos del piloto Kiran (lectura RBS simplificada).",
        bold=False,
    )
    # Insert table after caption - need to insert table right after cur
    t14 = clone_table_after(cur, tpl5)
    fill_table(
        t14,
        [
            ["Tipo", "Qué es (término)", "En Kiran", "Cantidad / límite", "Quién cuida"],
            [
                "Humanos",
                "Personas que producen el incremento",
                "Giannina (dir./frontend/PO), Nicolás (backend), Ari (nube), Skarlett (calidad/SM); técnico local a media jornada",
                "4 roles fijos; WIP <= 2 tarjetas/persona; sprint compromete ~80 % de capacidad",
                "Giannina (asignación); C-04 si bloqueo > 5 días",
            ],
            [
                "Financieros",
                "Presupuesto y flujo de caja del piloto",
                "Techo US$ 20.700 (propuesta Escenario C: 21.200); contingencia 12 % cerrada sin acta; Gemini + GCloud variables",
                "Desvío > 10 % detiene gasto no comprometido (E4)",
                "Ari (Excel / consola)",
            ],
            [
                "Materiales / técnicos",
                "Infra, hardware y software necesarios para construir",
                "Google Cloud, Gemini API, ADK, ambiente de deploy, Project Libre, Trello, Excel; datalake mínimo (C-05d)",
                "Sin GPU/lakehouse enterprise en esta ventana; PII minimizada (ISO/IEC 27701)",
                "Nicolás + Ari (GCloud, ADK, datalake)",
            ],
        ],
    )

    style_body = prev  # tipografia del documento
    cur = insert_paragraph_after_table(
        t14,
        style_body,
        "6.2. Planificación de recursos",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Planificar recursos es preparar el viaje: mapa (plan), destino (objetivos/cortes) y qué se lleva "
        "(recursos). Estrategia de la clase: identificar qué se necesita, cuándo y cómo se obtiene. "
        "En Kiran: (1) EDT con responsables por paquete; (2) actividades en Project Libre con duración y "
        "recurso; (3) capa Scrum (sprints, backlog, Definition of Done); (4) calendario de cortes "
        "19 oct / 9 nov / 4 dic / cierre. Herramientas: Gantt (Project Libre), Trello (flujo), Excel (gasto). "
        "No se asumen recursos ilimitados: el segundo pase del cronograma ya es con capacidad limitada.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "6.3. Asignación y control",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Asignación (clase): cada recurso en el lugar y momento correctos — como roles en una obra. "
        "Control: monitorear y ajustar sobre la marcha. En Kiran la asignación vive en la EDT y en Trello; "
        "el control usa O4 (WIP y bloqueos), E4 (techo), C-04 (reasignación registrada) y el puntaje de "
        "contraparte (1-5). Reasignar solo en el tablero sin actualizar Project Libre/Excel es exactamente "
        "el fallo que C-04 evita: el plan deja de describir el trabajo real.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 15. Asignación y control de recursos (resumen operativo).",
        bold=False,
    )
    t15 = clone_table_after(cur, tpl3)
    fill_table(
        t15,
        [
            ["Práctica", "Cómo se aplica en Kiran", "Si se rompe"],
            [
                "Asignación por rol",
                "Un dueño por frente (dir./UI, backend, nube, calidad). GCloud/ADK/datalake: Nicolás + Ari",
                "No inventar un quinto perfil; CC si hace falta capacidad nueva",
            ],
            [
                "Límite WIP",
                "Máx. 2 tarjetas por persona; sprint ~80 % comprometido (20 % reserva de capacidad)",
                "No entrar C-05/C-06 encima: sale historia equivalente",
            ],
            [
                "Control de gasto",
                "Ari cada 2 semanas; tope API; CAPEX (puesta en marcha) vs OPEX (Gemini/GCloud/soporte)",
                "Desvío > 10 %: pausar gasto no comprometido (p. ej. chatbot)",
            ],
            [
                "Control de datos",
                "Roles de acceso + minimización; datalake mínimo alineado a ISO/IEC 27701 (C-05d)",
                "Sin evidencia de roles/minimización: no cargar dato real",
            ],
            [
                "Control de capacidad",
                "Bloqueo > 5 días -> C-04 (resolver o reasignar entre los 4 roles, con causa)",
                "Si no cabe sin romper 80 %/calidad: vuelve al backlog",
            ],
        ],
    )

    cur = insert_paragraph_after_table(
        t15,
        style_body,
        "6.4. Optimización de recursos",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Optimizar (clase) es reducir desperdicio y maximizar valor — «afilar el lápiz». En Kiran no se "
        "optimiza contratando de más ni vaciando el soporte local para pagar IA. Se optimiza con: "
        "reemplazo de historias (misma capacidad, otro alcance), faseo de C-05 (solo FAQ+canal ahora), "
        "C-06 antes que el chatbot (la cola hace usable lo que escala), medición soporte evitado vs "
        "gasto Gemini/GCloud, y rechazo de lakehouse/app ciudadana/modelo propio en esta ventana. "
        "Lección anti-Vista: acumular superficie sin cupo de integración no es optimización; es desperdicio diferido.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "6.5. Cruce con la gestión de cambios",
        bold=True,
    )
    cur = insert_paragraph_after(
        cur,
        "Todo CC que toque alcance, fecha, techo o roles es, a la vez, una decisión de recursos. "
        "C-01b/C-05b/C-06 solo entran con cupo WIP y historia que sale. Contingencia 12 % cerrada sin acta. "
        "Escenarios A/B/C de C-05b son decisiones de recurso financiero. Indicadores E4/E5 y O4/O6 "
        "conectan ambas disciplinas: sin recurso no hay cambio creíble; sin CC el recurso se gasta en silencio.",
        bold=False,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 16. Preguntas de la clase 2.3.1 respondidas para Kiran.",
        bold=False,
    )
    t16 = clone_table_after(cur, tpl2)
    fill_table(
        t16,
        [
            ["Pregunta (clase)", "Respuesta en Kiran"],
            [
                "¿Qué recursos son más críticos?",
                "El técnico local (dato verdadero) y los 4 roles con WIP 2; en caja, el techo + tope Gemini/GCloud.",
            ],
            [
                "¿Cómo asegurar eficiencia en asignación y control?",
                "Dueño por frente, WIP, C-04 registrado, Excel quincenal (E4), Tablas 12-13 de indicadores.",
            ],
            [
                "¿Qué desafíos y cómo resolverlos?",
                "Scope creep y saturación (tipo Vista): CC + reemplazo de historia; costo IA: escenarios A/B/C y pausa si IA > ahorro; datos: C-05d / ISO 27701.",
            ],
        ],
    )

    # Actualizar cierre
    try:
        cierre_txt = find_para(doc, startswith="Proyecto Kiran")
        set_para(
            cierre_txt,
            (cierre_txt.text or "").rstrip()
            + " Incluye ítem 6 (gestión de recursos, clase 2.3.1): tipos, planificación, "
            "asignación/control, optimización y cruce con CC; Tablas 14-16.",
            bold=False,
        )
    except KeyError:
        pass

    # Ampliar Tabla 11 si tiene filas libres / agregar fila
    try:
        # tables[-1] should still be Tabla 11 before we added 3 tables... after insert, Tabla 11 is earlier
        t11 = None
        for t in doc.tables:
            if t.rows and "Pregunta del caso" in (t.rows[0].cells[0].text or ""):
                t11 = t
                break
        if t11 is not None:
            ensure_rows(t11, len(t11.rows) + 1)
            last = t11.rows[-1]
            set_cell_text(last.cells[0], "¿Cómo se gestionan los recursos?")
            set_cell_text(
                last.cells[1],
                "Ítem 6 / Tablas 14-16: humanos (4 roles, WIP 2, técnico local), financieros "
                "(techo, E4, escenarios C-05b), materiales (GCloud/Gemini/ADK/datalake mínimo). "
                "Plan en Project Libre + Scrum; control con C-04 y KPIs; optimización por faseo y reemplazo de historias.",
            )
    except Exception as e:
        print("Aviso Tabla 11:", e)

    doc.save(str(DOCX))
    shutil.copy2(DOCX, OUT_DL)
    print(f"OK: {DOCX}")
    print(f"OK: {OUT_DL}")
    print(f"Tablas totales: {len(Document(str(DOCX)).tables)}")


if __name__ == "__main__":
    main()
