import pdfplumber
import re

data = []

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        # Ejemplo: buscar líneas con "Provincia" o "Expediente"
        for line in text.split("\n"):
            if re.search(r"(Provincia|Expediente|Sentencia)", line, re.IGNORECASE):
                data.append(line)

df = pd.DataFrame(data, columns=["Texto"])
df.to_csv("datos_filtrados.csv", index=False)
