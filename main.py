import os
import logging
from datetime import datetime
from ocr_processor import extraer_texto_de_imagen, extraer_texto_de_pdf
from ia_processor import IAProcessor
from excel_generator import ExcelGenerator
import config

# Configurar logging
logging.basicConfig(
    filename=os.path.join(config.OUTPUT_DIR, 'procesamiento.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def procesar_facturas():
    """Función principal que orquesta el procesamiento"""
    try:
        # Verificar carpetas
        os.makedirs(config.FACTURAS_DIR, exist_ok=True)
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)
        
        ia_processor = IAProcessor()
        excel_generator = ExcelGenerator()
        datos_facturas = []
        
        logging.info("Iniciando procesamiento de facturas")
        
        for archivo in os.listdir(config.FACTURAS_DIR):
            if not archivo.lower().endswith(('.pdf', '.png', '.jpg', '.jpeg')):
                continue
                
            ruta_completa = os.path.join(config.FACTURAS_DIR, archivo)
            logging.info(f"Procesando archivo: {archivo}")
            
            try:
                # Extraer texto
                if archivo.lower().endswith('.pdf'):
                    texto = extraer_texto_de_pdf(ruta_completa)
                else:
                    texto = extraer_texto_de_imagen(ruta_completa)
                
                if not texto:
                    logging.warning(f"No se extrajo texto de {archivo}")
                    continue
                
                # Procesar con IA
                datos = ia_processor.procesar_texto_factura(texto)
                if not datos:
                    logging.warning(f"No se obtuvieron datos de {archivo}")
                    continue
                
                datos['Archivo Origen'] = archivo
                datos['Fecha Procesamiento'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                datos_facturas.append(datos)
                logging.info(f"Datos extraídos de {archivo}: {len(datos)} campos")
                
            except Exception as e:
                logging.error(f"Error procesando {archivo}: {str(e)}")
                continue
        
        # Generar Excel
        if datos_facturas:
            if excel_generator.crear_excel(datos_facturas):
                logging.info(f"Excel generado con {len(datos_facturas)} facturas procesadas")
            else:
                logging.error("Error al generar archivo Excel")
        else:
            logging.warning("No se procesaron facturas válidas")
            
    except Exception as e:
        logging.error(f"Error en el proceso principal: {str(e)}")

if __name__ == "__main__":
    procesar_facturas()