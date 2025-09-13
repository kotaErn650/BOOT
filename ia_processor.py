from ollama import Client
import json
import re
import config

class IAProcessor:
    def __init__(self):
        self.client = Client(host=config.OLLAMA_HOST)
    
    def procesar_texto_factura(self, texto):
        """Envía texto a Mistral para extracción estructurada"""
        prompt = self._construir_prompt(texto)
        
        try:
            response = self.client.generate(
                model=config.OLLAMA_MODEL,
                prompt=prompt,
                format='json',
                options={'temperature': 0.1}
            )
            return self._parsear_respuesta(response['response'])
        except Exception as e:
            print(f"Error en procesamiento IA: {str(e)}")
            return {}
    
    def _construir_prompt(self, texto):
        """Construye el prompt para el modelo"""
        return f"""
        Eres un experto en facturación ecuatoriana de Zona Franca. Extrae la siguiente información:
        {json.dumps(config.CAMPOS_REQUERIDOS, indent=2)}
        
        Reglas:
        1. Devuelve SOLO JSON válido
        2. Usa null para campos no encontrados
        3. Fechas en formato YYYY-MM-DD
        4. Valores numéricos sin símbolos de moneda
        
        Texto de la factura:
        {texto[:8000]}  # Limitar por contexto
        """
    
    def _parsear_respuesta(self, respuesta):
        """Limpia y parsea la respuesta de la IA"""
        try:
            # Limpiar respuesta
            respuesta_limpia = re.sub(r'```json|```', '', respuesta).strip()
            return json.loads(respuesta_limpia)
        except json.JSONDecodeError:
            print("Error parseando JSON, intentando reparar...")
            # Intento de reparación básica
            respuesta_limpia = re.sub(r',\s*([}\]])', r'\1', respuesta_limpia)
            return json.loads(respuesta_limpia)