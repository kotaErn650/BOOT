import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
import config
from preprocesamiento import mejorar_imagen

# Configurar Tesseract
pytesseract.pytesseract.tesseract_cmd = config.TESSERACT_CMD


POPPLER_PATH = r"C:\poppler\Library\bin"

def extraer_texto_de_imagen(imagen_path):
    """Extrae texto de una imagen con preprocesamiento"""
    try:
        img_mejorada = mejorar_imagen(imagen_path)
        if img_mejorada:
            texto = pytesseract.image_to_string(img_mejorada, lang='spa')
            return texto.strip()
        return ""
    except Exception as e:
        print(f"Error en OCR de imagen {imagen_path}: {str(e)}")
        return ""

def extraer_texto_de_pdf(pdf_path):
    """Convierte PDF a imágenes y extrae texto"""
    try:
        # ✅ AÑADE EL PARÁMETRO poppler_path AQUÍ
        paginas = convert_from_path(
            pdf_path, 
            dpi=300,
            poppler_path=POPPLER_PATH  # ← Esta línea es la clave
        )
        texto_completo = ""
        
        for i, pagina in enumerate(paginas):
            temp_img_path = os.path.join(config.OUTPUT_DIR, f"temp_page_{i}.png")
            pagina.save(temp_img_path, 'PNG')
            texto_pagina = extraer_texto_de_imagen(temp_img_path)
            texto_completo += texto_pagina + "\n"
            
            # ✅ MEJOR MANEJO DE ARCHIVOS TEMPORALES
            if os.path.exists(temp_img_path):
                os.remove(temp_img_path)
            
        return texto_completo.strip()
    except Exception as e:
        print(f"Error procesando PDF {pdf_path}: {str(e)}")
        return ""