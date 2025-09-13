import os

# Configuración de rutas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FACTURAS_DIR = os.path.join(BASE_DIR, 'facturas')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')

# Configuración Tesseract (Windows)
TESSERACT_CMD = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Configuración Ollama
OLLAMA_HOST = 'http://localhost:11434'
OLLAMA_MODEL = 'mistral'

# Campos requeridos para facturas de Zona Franca
CAMPOS_REQUERIDOS = [
    "Número de Factura",
    "Fecha de Emisión",
    "RUC/Identificación Emisor",
    "Nombre Emisor",
    "RUC/Identificación Receptor",
    "Nombre Receptor",
    "Subtotal",
    "IVA",
    "Total",
    "Autorización SRI",
    "Clave de Acceso",
    "Zona Franca",
    "Regimen Especial"
]

# Configuración Excel
EXCEL_COLUMN_WIDTHS = {
    "Número de Factura": 20,
    "Fecha de Emisión": 15,
    "Nombre Emisor": 40,
    "Total": 15
}