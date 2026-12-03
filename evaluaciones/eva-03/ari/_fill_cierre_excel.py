"""Copia el tablero KPI de Eva 2 y registra el cierre financiero al 9 dic 2026."""
from pathlib import Path
import shutil

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "eva-02" / "informe" / "Tablero-KPI-Kiran.xlsx"
DST = Path(__file__).resolve().parent / "Tablero-KPI-Kiran-cierre-9dic.xlsx"


def main() -> None:
    shutil.copyfile(SRC, DST)
    wb = load_workbook(DST)
    ws = wb["Tablero"]

    ws["A2"] = (
        "Equipo Kiran · Gestión de Proyectos de Software · Sección 001-V · "
        "Corte de cierre: 9 de diciembre de 2026 · Ventana del piloto: 14 sep – 9 dic 2026"
    )
    ws["A5"] = "RESUMEN DEL CORTE · 9 DE DICIEMBRE DE 2026 · CIERRE Y TRASPASO"

    # Tarjetas del resumen: corte de cierre (filas 25–28), no el 19 oct.
    ws["A7"] = "=E25"
    ws["C7"] = "=E26"
    ws["F7"] = "=E27"
    ws["I7"] = "=E28"
    ws["A8"] = "=D25"
    ws["C8"] = "=F26"
    ws["J7"] = (
        '=IF(COUNTIF(H25:H28,"Rojo")>0,'
        '"Aplicar la acción de la regla en rojo antes de sumar trabajo nuevo.",'
        '"Los indicadores registrados están en verde: gasto igual a la base, '
        'contingencia sin uso y C-05 diferido.")'
    )

    # 9 nov: real = plan. Gasto 14.672 ya salía como planificado en Eva 2.
    ws["E17"] = 0.782
    ws["F17"] = 0
    ws["G17"] = "No aplica"
    ws["E18"] = 14672
    ws["E19"] = 4

    # 4 dic
    ws["E21"] = 0.977
    ws["F21"] = 0
    ws["G21"] = "No aplica"
    ws["E22"] = 18434
    ws["E23"] = 4

    # 9 dic
    ws["E25"] = 1
    ws["F25"] = 0
    ws["G25"] = "No aplica"
    ws["E26"] = 18810
    ws["E27"] = 4

    # Presupuesto al cierre (C35 seguía amarrado al 19 oct).
    ws["A35"] = "Gasto ejecutado al 9 dic"
    ws["C35"] = "=E26"
    ws["D36"] = "Base agotada en el cierre; contingencia intacta"
    ws["C37"] = 0
    ws["C39"] = 0
    ws["D32"] = "Techo vigente: C-05 no se autorizó en esta ventana"
    ws["J36"] = "Diferido a segunda fase. Techo vigente US$ 20.700."
    ws["F30"] = "SOLICITUD C-05 · DIFERIDA (NO CONSTRUIDA EN EL PILOTO)"

    ws["A49"] = (
        "Lectura: texto azul = dato registrado por el equipo; texto negro = fórmula. "
        "El 19 oct queda congelado (US$ 10.346). Los cortes posteriores cierran con "
        "real = plan: no hay desvío escrito. Defectos de nov y dic los carga calidad (E03-L2-03). "
        "C-05 diferido: API US$ 0 y techo US$ 20.700."
    )

    wb.save(DST)
    print("OK", DST)


if __name__ == "__main__":
    main()
