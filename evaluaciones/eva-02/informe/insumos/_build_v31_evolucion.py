# -*- coding: utf-8 -*-
"""Inserta bloques A-F en el Word NUEVO v3.1 (no toca el v3)."""
from __future__ import annotations

import shutil
from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "2.2.2-Gestion-cambios-y-recursos-Kiran v3.1.docx"
OUT_DL = Path(r"e:\DOWNLOADS\2.2.2-Gestion-cambios-y-recursos-Kiran v3.1.docx")
MARKER = "Línea base: la solución ANTES de la IA"


def set_run_font(run, *, bold=False, size_pt=12, name="Times New Roman"):
    run.bold = bold
    run.font.name = name
    run.font.size = Pt(size_pt)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)


def clear_runs(p: Paragraph) -> None:
    for child in list(p._p):
        if child.tag == qn("w:r"):
            p._p.remove(child)


def set_para(p: Paragraph, text: str, *, bold: bool = False, size_pt: int = 12) -> None:
    clear_runs(p)
    run = p.add_run(text)
    set_run_font(run, bold=bold, size_pt=size_pt)


def insert_paragraph_after(paragraph: Paragraph, text: str, *, bold: bool = False, size_pt: int = 12) -> Paragraph:
    new_p = deepcopy(paragraph._p)
    for child in list(new_p):
        if child.tag == qn("w:r"):
            new_p.remove(child)
    paragraph._p.addnext(new_p)
    new_para = Paragraph(new_p, paragraph._parent)
    run = new_para.add_run(text)
    set_run_font(run, bold=bold, size_pt=size_pt)
    return new_para


def insert_table_after_para(paragraph: Paragraph, template: Table) -> Table:
    new_tbl = deepcopy(template._tbl)
    paragraph._p.addnext(new_tbl)
    return Table(new_tbl, paragraph._parent)


def insert_paragraph_after_table(table: Table, style_para: Paragraph, text: str, *, bold: bool = False, size_pt: int = 12) -> Paragraph:
    new_p = deepcopy(style_para._p)
    for child in list(new_p):
        if child.tag == qn("w:r"):
            new_p.remove(child)
    table._tbl.addnext(new_p)
    new_para = Paragraph(new_p, style_para._parent)
    run = new_para.add_run(text)
    set_run_font(run, bold=bold, size_pt=size_pt)
    return new_para


def set_cell(cell, text: str) -> None:
    if not cell.paragraphs:
        cell.text = text
        return
    p0 = cell.paragraphs[0]
    clear_runs(p0)
    run = p0.add_run(text)
    set_run_font(run, bold=False, size_pt=10)
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)


def fill_table(table: Table, rows: list[list[str]]) -> None:
    while len(table.rows) < len(rows):
        table._tbl.append(deepcopy(table.rows[-1]._tr))
    while len(table.rows) > len(rows):
        table.rows[-1]._tr.getparent().remove(table.rows[-1]._tr)
    ncols = len(table.rows[0].cells)
    for i, vals in enumerate(rows):
        for j in range(ncols):
            set_cell(table.rows[i].cells[j], vals[j] if j < len(vals) else "")


def find_para(doc: Document, *, startswith: str | None = None, contains: str | None = None) -> Paragraph:
    for p in doc.paragraphs:
        t = p.text or ""
        if startswith is not None and t.startswith(startswith):
            return p
        if contains is not None and contains in t:
            return p
    raise KeyError(startswith or contains)


def find_table_by_header(doc: Document, header0: str) -> Table:
    for t in doc.tables:
        if (t.rows[0].cells[0].text or "").strip().startswith(header0):
            return t
    raise KeyError(header0)


def templates_by_cols(doc: Document) -> dict[int, Table]:
    out: dict[int, Table] = {}
    for t in doc.tables:
        n = len(t.columns)
        if n not in out:
            out[n] = t
    return out


def main() -> None:
    if not DOCX.exists():
        raise SystemExit(f"Falta v3.1: {DOCX}")

    doc = Document(str(DOCX))
    if any(MARKER in (p.text or "") for p in doc.paragraphs):
        print("Bloques A-F ya insertados; solo sincroniza a Downloads.")
        shutil.copy2(DOCX, OUT_DL)
        return

    tpl = templates_by_cols(doc)

    # Subtitulo
    try:
        act = find_para(doc, contains="Actividad 2.2.2")
        set_para(
            act,
            "Actividad 2.2.2 — Indicador 2.2  |  Recursos clase 2.3.1  |  Versión 3.1 "
            "(línea base, evolución y techo)",
            bold=False,
            size_pt=14,
        )
    except KeyError:
        pass

    # ---------- Bloque A: después de la tabla de cortes ----------
    cap2 = find_para(doc, contains="Tabla 2. Cortes")
    t_cortes = None
    for t in doc.tables:
        if (t.rows[0].cells[0].text or "").strip().startswith("Corte"):
            t_cortes = t
            break
    if t_cortes is None:
        raise SystemExit("No se encontró tabla de cortes")
    cur = insert_paragraph_after_table(
        t_cortes,
        cap2,
        MARKER,
        bold=True,
        size_pt=14,
    )
    cur = insert_paragraph_after(
        cur,
        "Antes del paquete de soporte con IA, el piloto ya tenía una solución comprometida. "
        "En simple: inventario validado → tablero → tickets con prueba → reporte del 4 de diciembre. "
        "El soporte era persona y WhatsApp. La plata del plan era US$ 20.700. Éramos los mismos cuatro "
        "roles, con máximo dos tarjetas abiertas por persona. Lo que cambia ahora no es «inventar Kiran»: "
        "es priorizar cola en el tablero, un chat FAQ con canal, y un depósito mínimo de datos.",
        bold=False,
        size_pt=12,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 2b. Línea base (solución ANTES del paquete IA / UX / DAT).",
        bold=False,
        size_pt=12,
    )
    t2b = insert_table_after_para(cur, tpl[3])
    fill_table(
        t2b,
        [
            ["Ámbito", "Cómo estaba (línea base)", "Qué NO estaba aún"],
            [
                "Alcance",
                "Inventario, tablero, tickets, reporte; REQ/INV/REP/CAP en control de cambios",
                "Chatbot FAQ, cola visual UX-01, datalake mínimo DAT-01",
            ],
            [
                "Soporte",
                "Persona contratada + consultas por WhatsApp",
                "Autoservicio FAQ ni canal que escale a ticket desde el chat",
            ],
            [
                "Datos",
                "Base del aplicativo + export del reporte",
                "Depósito mínimo de logs/trazas para el chat",
            ],
            [
                "Plata",
                "Techo US$ 20.700; contingencia 12 % cerrada sin acta",
                "Partida Gemini + Google Cloud del chatbot",
            ],
            [
                "Ritmo",
                "Cortes 19 oct / 9 nov / 4 dic / cierre; WIP ≤ 2; sprint ~80 %",
                "Esfuerzo extra de UX-01 + SOP-01b (hay que sacar otras historias)",
            ],
        ],
    )

    # ---------- Bloque B: reemplazar párrafo "Orden si hay cupo" ----------
    orden = find_para(doc, contains="Orden si hay cupo")
    set_para(
        orden,
        "Nueva priorización (DESPUÉS): no es la lista antigua renombrada. "
        "Es el orden en que el equipo acepta construir si hay cupo de personas.",
        bold=False,
        size_pt=12,
    )
    cur = insert_paragraph_after(
        orden,
        "Tabla 2c. Priorización del paquete (por qué va antes).",
        bold=False,
        size_pt=12,
    )
    t2c = insert_table_after_para(cur, tpl.get(4) or tpl[5])
    fill_table(
        t2c,
        [
            ["Orden", "Código", "Prioridad / urgencia", "Por qué va ahí"],
            [
                "1",
                "CAP-01",
                "Siempre vigente",
                "Si el plan y Trello no coinciden, el resto del registro miente",
            ],
            [
                "2",
                "UX-01",
                "Alta hacia el 9 nov",
                "Sin cola visible, lo que escale del chat vuelve a WhatsApp",
            ],
            [
                "3",
                "SOP-01b + DAT-01",
                "Alta post tablero usable",
                "FAQ + canal bajan carga; DAT-01 mínimo cuida el dato sin lakehouse",
            ],
            [
                "4",
                "REQ-01b",
                "Solo si cabe en sprint del 4 dic",
                "Prioridad + nota ayudan, pero no desplazan pruebas ni reporte",
            ],
            [
                "—",
                "SOP-01a / INV-01 construir / REP-01 / lakehouse",
                "Fuera de esta ventana",
                "Rompen techo, fecha o abren un segundo producto",
            ],
        ],
    )

    # ---------- Bloques C + D: después de la TABLA de registro (antes de Plata) ----------
    reg_table = None
    for t in doc.tables:
        h0 = (t.rows[0].cells[0].text or "").strip()
        h1 = (t.rows[0].cells[1].text or "").strip() if len(t.columns) > 1 else ""
        if h0.startswith("Código") and h1.startswith("Estado") and len(t.rows) >= 8:
            reg_table = t
            break
    if reg_table is None:
        raise SystemExit("No se encontró la tabla de registro")

    style_p = find_para(doc, contains="Tabla 7. Registro")
    cur = insert_paragraph_after_table(
        reg_table,
        style_p,
        "Evolución: costo, tiempo y esfuerzo (antes → con paquete)",
        bold=True,
        size_pt=14,
    )
    cur = insert_paragraph_after(
        cur,
        "En simple: las fechas de los cortes se mantienen. Lo que crece es el esfuerzo "
        "(hay que sacar historias) y la caja variable del chatbot. Por eso el techo deja de "
        "bastar en US$ 20.700 si se aprueba SOP-01b en serio.",
        bold=False,
        size_pt=12,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 7b. Evolución de la línea base al paquete UX + SOP + DAT.",
        bold=False,
        size_pt=12,
    )
    t7b = insert_table_after_para(cur, tpl[3])
    fill_table(
        t7b,
        [
            ["Dimensión", "Antes (línea base)", "Con paquete aprobado (v3.1)"],
            [
                "Techo de plata",
                "US$ 20.700",
                "US$ 21.200 (Escenario C: +500) — decisión del equipo",
            ],
            [
                "Caja nueva",
                "Sin partida Gemini/GCloud de chatbot",
                "Gemini + GCloud + colchón ≈ US$ 200–340 (tope API ~120)",
            ],
            [
                "Fechas de corte",
                "19 oct / 9 nov / 4 dic / cierre",
                "Iguales; no se mueve el calendario a la ligera",
            ],
            [
                "Presión de tiempo",
                "Ruta crítica del piloto original",
                "Más carga hacia el 9 nov (UX-01) y nov–dic (SOP-01b); 5–9 dic sigue sin construir",
            ],
            [
                "Esfuerzo (personas)",
                "4 roles; WIP ≤ 2; sin chatbot/cola",
                "+~13–22 días-persona con reemplazo de historias (no se suma una 5ª persona)",
            ],
            [
                "Soporte",
                "Casi todo humano / WhatsApp",
                "FAQ contiene parte; el resto escala; se mide ahorro vs factura IA",
            ],
        ],
    )
    cur = insert_paragraph_after_table(
        t7b,
        cur,
        "Tabla 7c. Impacto por código condicionado (HH / corte / caja).",
        bold=False,
        size_pt=12,
    )
    t7c = insert_table_after_para(cur, tpl.get(4) or tpl[5])
    fill_table(
        t7c,
        [
            ["Código", "Esfuerzo orientativo", "Corte que toca", "Caja"],
            ["UX-01", "4–7 pd (sobre todo UI)", "9 nov", "Casi 0 (horas del techo)"],
            ["SOP-01b", "4–6 pd integración + 2–3 pd FAQ", "Post 9 nov; no 5–9 dic", "Gemini/GCloud variable"],
            ["DAT-01", "Dentro del setup Nicolás/Ari", "Con SOP-01b", "Dentro de GCloud; sin lakehouse"],
            ["REQ-01b", "Historia equivalente que sale", "4 dic", "Sin gasto nuevo"],
            ["CAP-01", "Regla (sin construir módulo)", "Todo el piloto", "US$ 0"],
        ],
    )

    cur = insert_paragraph_after_table(
        t7c,
        cur,
        "Decisión de techo (Escenario C)",
        bold=True,
        size_pt=14,
    )
    cur = insert_paragraph_after(
        cur,
        "El chatbot no cabía «de regalo» dentro de los US$ 20.700 sin vaciar soporte humano "
        "en una zona compleja. Por eso este plan fija el Escenario C como decisión: "
        "ampliar el techo autorizado a US$ 21.200 (+ US$ 500). Mientras dirección no confirme "
        "esa ampliación (o, en su defecto, el Escenario B con acta), no se construye SOP-01b "
        "en silencio contra el techo viejo. El Escenario A (restar de soporte) queda como "
        "última opción.",
        bold=False,
        size_pt=12,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 7d. Decisión de techo frente a los escenarios A/B/C.",
        bold=False,
        size_pt=12,
    )
    t7d = insert_table_after_para(cur, tpl.get(4) or tpl[5])
    fill_table(
        t7d,
        [
            ["Escenario", "Techo", "Efecto en el equipo", "Decisión en este plan"],
            [
                "A. Absorber",
                "20.700",
                "Se come holgura/soporte; riesgo en zona compleja",
                "No recomendado como primera opción",
            ],
            [
                "B. Contingencia",
                "20.700 (reserva menor)",
                "Baja la reserva de terreno; exige acta",
                "Aceptable solo con razón escrita",
            ],
            [
                "C. Redimensionar",
                "21.200 (+500)",
                "Cubre Gemini/GCloud sin vaciar soporte",
                "Decisión recomendada y condicionante de SOP-01b",
            ],
        ],
    )

    # ---------- Bloque E: reforzar sección recursos ----------
    rec = find_para(doc, startswith="Cómo cuidamos los recursos")
    # Insertar después del párrafo introductorio de recursos
    intro_rec = None
    seen = False
    for p in doc.paragraphs:
        if p._p is rec._p:
            seen = True
            continue
        if seen and (p.text or "").strip():
            intro_rec = p
            break
    anchor = intro_rec or rec
    cur = insert_paragraph_after(
        anchor,
        "Recursos humanos (el foco principal)",
        bold=True,
        size_pt=14,
    )
    cur = insert_paragraph_after(
        cur,
        "La plata y las herramientas importan, pero el cuello de botella somos nosotros cuatro "
        "y el técnico local. No contratamos un quinto perfil ni un especialista agéntico externo "
        "en esta ventana. Si entra UX-01 o SOP-01b, sale una historia equivalente del sprint.",
        bold=False,
        size_pt=12,
    )
    cur = insert_paragraph_after(
        cur,
        "Tabla 10b. Carga humana antes y con el paquete.",
        bold=False,
        size_pt=12,
    )
    t10b = insert_table_after_para(cur, tpl.get(4) or tpl[5])
    fill_table(
        t10b,
        [
            ["Persona", "Antes (línea base)", "Con paquete (si cabe en WIP)", "Qué puede salir del sprint"],
            [
                "Giannina",
                "Dirección, frontend, control de cambios",
                "+ UI cola (UX-01) y UI del chat",
                "Historia de tablero no crítica del mismo tamaño",
            ],
            [
                "Nicolás",
                "Backend, inventario, tickets",
                "+ Integración Gemini/ADK y DAT-01 mínimo",
                "Historia de API/datos equivalente",
            ],
            [
                "Ari",
                "Nube, accesos, seguimiento de gasto",
                "+ Tope API, setup GCloud, lectura de factura",
                "Tareas de infra no críticas del período",
            ],
            [
                "Skarlett",
                "Calidad, pruebas, impacto",
                "+ Curar FAQ y revisar respuestas del chat",
                "Mejora no bloqueante del mismo sprint",
            ],
            [
                "Técnico local",
                "Carga estados; recurso frágil (no full time)",
                "Menos WhatsApp si UX-01+FAQ funcionan; sigue siendo humano en escalamiento",
                "No se reemplaza: el bot no cierra solo",
            ],
        ],
    )
    cur = insert_paragraph_after_table(
        t10b,
        cur,
        "Reglas que no negociamos: WIP ≤ 2 tarjetas por persona; el sprint compromete ~80 % de "
        "capacidad; bloqueo > 5 días dispara CAP-01 (Giannina reasigna entre los cuatro roles, con causa). "
        "Optimizar no es contratar más: es fasear y reemplazar historias (lección anti-Vista).",
        bold=False,
        size_pt=12,
    )

    # ---------- Bloque F: reformular Tabla 15 (leyenda) ----------
    # Buscar caption y tabla con header "Antes"
    try:
        cap15 = find_para(doc, contains="Tabla 15")
        set_para(
            cap15,
            "Tabla 15. De la línea base a los códigos nuevos (no es solo un renombre).",
            bold=True,
            size_pt=12,
        )
    except KeyError:
        pass
    try:
        ley = find_para(doc, startswith="Leyenda:")
        set_para(
            ley,
            "Puente línea base ↔ códigos nuevos",
            bold=True,
            size_pt=14,
        )
    except KeyError:
        pass

    t15 = None
    for t in doc.tables:
        h0 = (t.rows[0].cells[0].text or "").strip()
        h1 = (t.rows[0].cells[1].text or "").strip() if len(t.columns) > 1 else ""
        if h0 == "Antes" and h1 == "Ahora":
            t15 = t
            break
    if t15 is not None:
        # Expand to 4 columns if needed — clone a 4-col template in place is hard;
        # fill using 2-col by packing, OR replace table with 4-col after caption.
        # Better: insert new 4-col table after caption and remove old t15.
        try:
            cap15 = find_para(doc, contains="Tabla 15")
        except KeyError:
            cap15 = find_para(doc, contains="Puente línea base")
        new_t = insert_table_after_para(cap15, tpl.get(4) or tpl[5])
        fill_table(
            new_t,
            [
                ["Código nuevo", "Pedido", "¿Estaba en la línea base?", "Qué cambia con el paquete IA/UX"],
                [
                    "REQ-01a / REQ-01b",
                    "Foto vs prioridad+nota en ticket",
                    "Sí (como C-01)",
                    "Sigue: foto cerrada; prioridad+nota condicionada",
                ],
                [
                    "INV-01",
                    "Segundo punto de inventario",
                    "Sí (como C-02)",
                    "Sigue rechazado en esta ventana",
                ],
                [
                    "REP-01",
                    "Servicio externo de reporte",
                    "Sí (como C-03)",
                    "Sigue cerrado",
                ],
                [
                    "CAP-01",
                    "Capacidad / WIP / bloqueos",
                    "Sí (como C-04)",
                    "Sigue como regla; más crítica si entra UX/SOP",
                ],
                [
                    "UX-01",
                    "Cola o filtros en el tablero",
                    "No como foco de construcción",
                    "NUEVO en priorización; antes que el chatbot",
                ],
                [
                    "SOP-01b",
                    "Chat FAQ + canal",
                    "No",
                    "NUEVO; exige techo 21.200 o contingencia con acta",
                ],
                [
                    "SOP-01a",
                    "App ciudadana / IA de flota / reemplazo total",
                    "No",
                    "Identificado a futuro; fuera de sep–dic 2026",
                ],
                [
                    "DAT-01",
                    "Datalake mínimo",
                    "No (solo app + export)",
                    "NUEVO mínimo con privacidad; lakehouse solo con CC",
                ],
                [
                    "C-01…C-06",
                    "Códigos del registro anterior",
                    "Sí (documento v2)",
                    "Quedan como alias; el registro vigente usa familia REQ/…/DAT",
                ],
            ],
        )
        # Remove old 2-col legend table
        t15._tbl.getparent().remove(t15._tbl)

    # Ajuste cierre
    try:
        cierre = find_para(doc, startswith="Proyecto Kiran")
        set_para(
            cierre,
            "Proyecto Kiran · Duoc UC, sede Puente Alto · Dirección: Giannina Guerrero · "
            "Ventana 14 sep–9 dic 2026 · Techo de partida US$ 20.700 · "
            "Decisión de este plan: techo US$ 21.200 (Escenario C) si se aprueba SOP-01b. "
            "Versión 3.1: agrega línea base pre-IA, nueva priorización, evolución costo/tiempo/HH "
            "y foco en recursos humanos. El archivo v3 permanece como versión previa.",
            bold=False,
            size_pt=12,
        )
    except KeyError:
        pass

    # Mencionar techo en intro si habla de 20.700
    try:
        intro = find_para(doc, contains="techo de partida de US$ 20.700")
        if "21.200" not in (intro.text or ""):
            set_para(
                intro,
                (intro.text or "").rstrip()
                + " Si entra el paquete SOP-01b, este plan decide redimensionar a US$ 21.200 (ver decisión de techo).",
                bold=False,
                size_pt=12,
            )
    except KeyError:
        pass

    doc.save(str(DOCX))
    shutil.copy2(DOCX, OUT_DL)
    d2 = Document(str(DOCX))
    print(f"OK: {DOCX}")
    print(f"OK: {OUT_DL}")
    print(f"paras={len(d2.paragraphs)} tables={len(d2.tables)}")
    blob = "\n".join(p.text for p in d2.paragraphs)
    for k in [MARKER, "Tabla 2b", "Tabla 2c", "Tabla 7b", "Tabla 7d", "Tabla 10b", "21.200", "Versión 3.1"]:
        print(("OK" if k in blob else "MISS"), k)
    # v3 untouched check hint
    v3 = Path(r"e:\DOWNLOADS\2.2.2-Gestion-cambios-y-recursos-Kiran v3.docx")
    print("v3 size still", v3.stat().st_size if v3.exists() else None)


if __name__ == "__main__":
    main()
