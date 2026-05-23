"""
Bot de Contabilidad Robusto - Lee archivos Excel complejos y genera reportes financieros
Características:
- Lectura de múltiples hojas de Excel
- Validación y limpieza de datos
- Cálculo de ingresos, gastos y balances
- Reportes por categoría, período y departamento
- Manejo robusto de errores
"""

import pandas as pd
import os
import sys
from datetime import datetime
from pathlib import Path

class BotContabilidad:
    def __init__(self):
        self.df = None
        self.errores = []
        self.advertencias = []
        
    def leer_excel(self, archivo):
        """Lee archivo Excel con manejo robusto de errores"""
        try:
            if not os.path.exists(archivo):
                raise FileNotFoundError(f" Archivo no encontrado: {archivo}")
            
            print(f" Leyendo archivo: {archivo}")
            
            # Leer primero para identificar hojas disponibles
            excel_file = pd.ExcelFile(archivo)
            print(f"    Hojas disponibles: {excel_file.sheet_names}")
            
            # Leer la primera hoja (o especificar cuál)
            self.df = pd.read_excel(archivo, sheet_name=0)
            print(f" Archivo cargado exitosamente ({len(self.df)} filas)")
            return True
            
        except FileNotFoundError as e:
            self.errores.append(str(e))
            print(str(e))
            return False
        except Exception as e:
            self.errores.append(f"Error al leer Excel: {str(e)}")
            print(f" Error: {str(e)}")
            return False
    
    def validar_datos(self):
        """Valida la estructura y contenido de los datos"""
        if self.df is None or self.df.empty:
            print(" No hay datos para validar")
            return False
        
        print("\n Validando datos...")
        
        # Mostrar columnas
        columnas = self.df.columns.tolist()
        print(f"   Columnas encontradas: {columnas}")
        
        # Buscar columnas requeridas para contabilidad
        columnas_requeridas = ['Fecha', 'Tipo', 'Categoría', 'Monto']
        columnas_encontradas = []
        
        for col_req in columnas_requeridas:
            encontrada = any(col_req.lower() in str(col).lower() for col in columnas)
            if encontrada:
                columnas_encontradas.append(col_req)
            else:
                self.advertencias.append(f"️  Columna '{col_req}' no encontrada")
        
        print(f"    Columnas válidas: {len(columnas_encontradas)}/{len(columnas_requeridas)}")
        
        # Validar datos faltantes
        filas_vacias = self.df.isnull().sum()
        if filas_vacias.sum() > 0:
            print(f"   ️  Datos faltantes: {filas_vacias[filas_vacias > 0].to_dict()}")
        
        # Limpiar columnas completamente vacías
        self.df = self.df.dropna(axis=1, how='all')
        
        # Eliminar filas completamente vacías
        self.df = self.df.dropna(how='all')
        
        print(f" Validación completada ({len(self.df)} filas finales)")
        return True
    
    def normalizar_datos(self):
        """Normaliza nombres de columnas y tipos de datos"""
        print("\n️  Normalizando datos...")
        
        # Normalizar nombres de columnas
        self.df.columns = self.df.columns.str.strip()
        self.df.columns = self.df.columns.str.lower()
        
        # Encontrar y renombrar columnas clave
        mapeo_columnas = {
            'fecha': ['fecha', 'date', 'día'],
            'tipo': ['tipo', 'type', 'transacción'],
            'categoría': ['categoría', 'categoria', 'category', 'concepto'],
            'monto': ['monto', 'amount', 'valor', 'cantidad', 'total'],
            'descripción': ['descripción', 'descripcion', 'description', 'concepto']
        }
        
        for nombre_nuevo, variantes in mapeo_columnas.items():
            for col in self.df.columns:
                if col in variantes:
                    self.df = self.df.rename(columns={col: nombre_nuevo})
                    break
        
        # Convertir monto a numérico
        if 'monto' in self.df.columns:
            self.df['monto'] = pd.to_numeric(self.df['monto'], errors='coerce')
        
        # Convertir fecha a datetime
        if 'fecha' in self.df.columns:
            self.df['fecha'] = pd.to_datetime(self.df['fecha'], errors='coerce')
        
        # Normalizar tipo (Ingreso/Egreso)
        if 'tipo' in self.df.columns:
            self.df['tipo'] = self.df['tipo'].str.upper().str.strip()
        
        print(" Datos normalizados")
        return True
    
    def generar_reporte(self):
        """Genera reporte contable completo"""
        if self.df is None or self.df.empty:
            print(" No hay datos para generar reporte")
            return
        
        print("\n" + "="*70)
        print(" REPORTE CONTABLE")
        print("="*70)
        
        # Resumen general
        if 'monto' in self.df.columns and 'tipo' in self.df.columns:
            ingresos = self.df[self.df['tipo'] == 'INGRESO']['monto'].sum()
            egresos = self.df[self.df['tipo'] == 'EGRESO']['monto'].sum()
            balance = ingresos - egresos
            
            print(f"\n RESUMEN FINANCIERO")
            print(f"   Ingresos:  $ {ingresos:,.2f}")
            print(f"   Egresos:   $ {egresos:,.2f}")
            print(f"   Balance:   $ {balance:,.2f}")
            
            # Reporte por categoría
            if 'categoría' in self.df.columns:
                print(f"\n DESGLOSE POR CATEGORÍA")
                reporte_cat = self.df.groupby(['categoría', 'tipo'])['monto'].sum().unstack(fill_value=0)
                print(reporte_cat.to_string())
            
            # Reporte por período
            if 'fecha' in self.df.columns:
                print(f"\n DESGLOSE POR MES")
                self.df['mes'] = pd.to_datetime(self.df['fecha']).dt.to_period('M')
                reporte_mes = self.df.groupby(['mes', 'tipo'])['monto'].sum().unstack(fill_value=0)
                print(reporte_mes.to_string())
        
        # Mostrar primeras filas
        print(f"\n PRIMERAS TRANSACCIONES")
        print(self.df.head(10).to_string())
        
        print("\n" + "="*70)
    
    def exportar_reporte(self, archivo_salida="reporte_contable.xlsx"):
        """Exporta reporte a Excel"""
        try:
            with pd.ExcelWriter(archivo_salida, engine='openpyxl') as writer:
                # Hoja 1: Datos originales
                self.df.to_excel(writer, sheet_name='Transacciones', index=False)
                
                # Hoja 2: Resumen por categoría
                if 'categoría' in self.df.columns and 'tipo' in self.df.columns:
                    resumen = self.df.groupby(['categoría', 'tipo'])['monto'].sum().unstack(fill_value=0)
                    resumen.to_excel(writer, sheet_name='Resumen por Categoría')
                
                # Hoja 3: Resumen por período
                if 'fecha' in self.df.columns:
                    self.df['mes'] = pd.to_datetime(self.df['fecha']).dt.to_period('M')
                    resumen_mes = self.df.groupby(['mes', 'tipo'])['monto'].sum().unstack(fill_value=0)
                    resumen_mes.to_excel(writer, sheet_name='Resumen por Mes')
            
            print(f" Reporte exportado a: {archivo_salida}")
            return True
        except Exception as e:
            print(f" Error al exportar: {str(e)}")
            return False
    
    def mostrar_diagnostico(self):
        """Muestra estado del bot"""
        print("\n DIAGNÓSTICO")
        print(f"   Errores: {len(self.errores)}")
        if self.errores:
            for error in self.errores:
                print(f"      - {error}")
        
        print(f"   Advertencias: {len(self.advertencias)}")
        if self.advertencias:
            for adv in self.advertencias:
                print(f"      - {adv}")

# EJECUCIÓN
if __name__ == "__main__":
    print("Bot de Contabilidad v2.0 - Iniciando...\n")
    
    bot = BotContabilidad()
    
    # Cambiar el nombre del archivo según sea necesario
    archivo = "datos_clientes.xlsx"
    
    if bot.leer_excel(archivo):
        if bot.validar_datos():
            bot.normalizar_datos()
            bot.generar_reporte()
            bot.exportar_reporte("reporte_contable.xlsx")
    
    bot.mostrar_diagnostico()
