from fpdf import FPDF


def export_pdf(filename, chart):
    pdf = FPDF(orientation="L")
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)

    margin = 10
    cell_h = 12

    max_cols = max(len(r) for r in chart)
    usable_w = pdf.w - 2 * margin
    cell_w = usable_w / max_cols

    start_y = margin

    for row_idx, row in enumerate(reversed(chart)):
        y = start_y + row_idx * cell_h
        x = margin

        for name in row:
            pdf.set_xy(x, y)
            pdf.cell(cell_w, cell_h, name or "", border=1, align="C")
            x += cell_w

    pdf.output(filename)
