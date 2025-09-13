from PIL import Image, ImageEnhance
import numpy as np
import cv2
import config

def mejorar_imagen(imagen_path):
    """Mejora la calidad de imagen para OCR"""
    try:
        img = Image.open(imagen_path)
        
        # Convertir a escala de grises
        img = img.convert('L')
        
        # Mejorar contraste
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(2.0)
        
        # Convertir a array numpy para OpenCV
        img_array = np.array(img)
        
        # Aplicar umbral adaptativo
        img_processed = cv2.adaptiveThreshold(
            img_array, 255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 11, 2
        )
        
        return Image.fromarray(img_processed)
    except Exception as e:
        print(f"Error en preprocesamiento de {imagen_path}: {str(e)}")
        return None