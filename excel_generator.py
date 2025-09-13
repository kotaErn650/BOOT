import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment
import config

class ExcelGenerator:
    def __init__(self):
        self.output_path = os.path.join(config.OUTPUT_DIR, 'facturas_procesadas.xlsx')
    
    def crear_excel(self, datos):
        """Crea o actualiza archivo Excel con los datos"""
        try:
            df = pd.DataFrame(datos)
            
            # Si el archivo existe, cargarlo y añadir nuevos datos
            if os.path.exists(self.output_path):
                book = load_workbook(self.output_path)
                writer = pd.ExcelWriter(self.output_path, engine='openpyxl') 
                writer.book = book
                writer.sheets = {ws.title: ws for ws in book.worksheets}
                
                # Leer datos existentes
                existing_df = pd.read_excel(self.output_path)
                df = pd.concat([existing_df, df], ignore_index=True)
                
                df.to_excel(writer, index=False)
                writer.close()
            else:
                df.to_excel(self.output_path, index=False, engine='openpyxl')
            
            self._formatear_excel()
            return True
        except Exception as e:
            print(f"Error generando Excel: {str(e)}")
            return False
    
    def _formatear_excel(self):
        """Aplica formato al archivo Excel"""
        try:
            book = load_workbook(self.output_path)
            sheet = book.active
            
            # Ajustar anchos de columna
            for col_name, width in config.EXCEL_COLUMN_WIDTHS.items():
                col_letter = self._get_column_letter(sheet, col_name)
                if col_letter:
                    sheet.column_dimensions[col_letter].width = width
            
            # Formato de cabecera
            for cell in sheet[1]:
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal='center')
            
            book.save(self.output_path)
        except Exception as e:
            print(f"Error aplicando formato Excel: {str(e)}")
    
    def _get_column_letter(self, sheet, col_name):
        """Obtiene la letra de columna por nombre"""
        for cell in sheet[1]:
            if cell.value == col_name:
                return cell.column_letter
        return None