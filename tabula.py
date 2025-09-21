import tabula
import pandas as pd

# Ruta al PDF
pdf_path = "S-Appendices-2024-05-25.pdf"

# Extraer todas las tablas
tables = tabula.read_pdf(pdf_path, pages="all", multiple_tables=True, lattice=True)

# Guardar cada tabla en CSV
for i, table in enumerate(tables):
    table.to_csv(f"tabla_{i}.csv", index=False)
