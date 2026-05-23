"""
Módulo Avanzado de Contabilidad
Extensiones opcionales para el Bot de Contabilidad
- Filtros avanzados
- Análisis estadístico
- Gráficos
- Filtro por fecha
- Búsqueda por descripción
"""

import pandas as pd
import os
from datetime import datetime

class BotContabilidadAvanzado:
    """Extensión avanzada del bot de contabilidad"""
    
    def __init__(self, df):
        self.df = df.copy()
    
    def filtrar_por_fecha(self, fecha_inicio, fecha_fin):
        """Filtra transacciones entre dos fechas"""
        df_filtrado = self.df[
            (self.df['fecha'] >= fecha_inicio) & 
            (self.df['fecha'] <= fecha_fin)
        ]
        return df_filtrado
    
    def filtrar_por_categoria(self, categoria):
        """Filtra por una categoría específica"""
        return self.df[self.df['categoría'].str.contains(categoria, case=False, na=False)]
    
    def filtrar_por_tipo(self, tipo):
        """Filtra solo ingresos o egresos"""
        return self.df[self.df['tipo'] == tipo.upper()]
    
    def buscar_descripcion(self, palabra):
        """Busca en el campo descripción"""
        return self.df[self.df['descripción'].str.contains(palabra, case=False, na=False)]
    
    def generar_analisis_estadistico(self):
        """Genera análisis estadístico de los datos"""
        print("\n" + "="*70)
        print(" ANÁLISIS ESTADÍSTICO")
        print("="*70)
        
        if 'monto' in self.df.columns:
            print(f"\n ESTADÍSTICAS DE MONTOS")
            print(f"   Monto Promedio:     $ {self.df['monto'].mean():,.2f}")
            print(f"   Monto Máximo:       $ {self.df['monto'].max():,.2f}")
            print(f"   Monto Mínimo:       $ {self.df['monto'].min():,.2f}")
            print(f"   Desviación Estándar: $ {self.df['monto'].std():,.2f}")
            print(f"   Total Transacciones: {len(self.df)}")
        
        if 'tipo' in self.df.columns:
            print(f"\n DISTRIBUCIÓN POR TIPO")
            dist_tipo = self.df['tipo'].value_counts()
            for tipo, cantidad in dist_tipo.items():
                porcentaje = (cantidad / len(self.df)) * 100
                print(f"   {tipo}: {cantidad} ({porcentaje:.1f}%)")
        
        if 'categoría' in self.df.columns:
            print(f"\n️  TOP 5 CATEGORÍAS")
            top_cat = self.df['categoría'].value_counts().head(5)
            for cat, cantidad in top_cat.items():
                print(f"   {cat}: {cantidad}")
    
    def generar_reporte_por_departamento(self):
        """Genera reporte desglosado por departamento"""
        if 'departamento' not in self.df.columns:
            print(" Columna 'departamento' no encontrada")
            return
        
        print("\n" + "="*70)
        print(" REPORTE POR DEPARTAMENTO")
        print("="*70)
        
        reporte = self.df.groupby('departamento').agg({
            'monto': ['sum', 'count', 'mean']
        }).round(2)
        
        print(reporte.to_string())
    
    def detectar_anomalias(self, umbral_desviaciones=2):
        """Detecta transacciones anómalas basadas en desviación estándar"""
        print("\n" + "="*70)
        print("️  DETECCIÓN DE ANOMALÍAS")
        print("="*70)
        
        if 'monto' not in self.df.columns:
            print(" No se puede analizar montos")
            return
        
        media = self.df['monto'].mean()
        std = self.df['monto'].std()
        
        anomalias = self.df[
            (self.df['monto'] > media + (umbral_desviaciones * std)) |
            (self.df['monto'] < media - (umbral_desviaciones * std))
        ]
        
        if len(anomalias) > 0:
            print(f"\n Se encontraron {len(anomalias)} transacciones anómalas:")
            print(anomalias[['fecha', 'categoría', 'monto', 'descripción']].to_string())
        else:
            print("\n No se encontraron anomalías")
    
    def generar_tendencias(self):
        """Analiza tendencias mensuales"""
        if 'mes' not in self.df.columns:
            return
        
        print("\n" + "="*70)
        print(" ANÁLISIS DE TENDENCIAS")
        print("="*70)
        
        tendencia = self.df.groupby('mes')['monto'].sum()
        
        print("\n BALANCE MENSUAL")
        for mes, balance in tendencia.items():
            estado = "↑ Positivo" if balance > 0 else "↓ Negativo"
            print(f"   {mes}: $ {balance:,.2f} {estado}")
    
    def exportar_filtrado(self, filtro_datos, nombre_archivo):
        """Exporta datos filtrados a Excel"""
        try:
            filtro_datos.to_excel(nombre_archivo, index=False)
            print(f" Reporte exportado a: {nombre_archivo}")
            return True
        except Exception as e:
            print(f" Error al exportar: {str(e)}")
            return False
    
    def generar_resumen_ejecutivo(self):
        """Genera resumen ejecutivo para presentaciones"""
        print("\n" + "="*70)
        print(" RESUMEN EJECUTIVO")
        print("="*70)
        
        total_filas = len(self.df)
        periodo_inicio = self.df['fecha'].min()
        periodo_fin = self.df['fecha'].max()
        
        print(f"\nPERÍODO: {periodo_inicio} a {periodo_fin}")
        print(f"Total de transacciones: {total_filas}")
        
        if 'monto' in self.df.columns and 'tipo' in self.df.columns:
            ingresos = self.df[self.df['tipo'] == 'INGRESO']['monto'].sum()
            egresos = self.df[self.df['tipo'] == 'EGRESO']['monto'].sum()
            balance = ingresos + egresos
            
            print(f"\n RESULTADO FINANCIERO")
            print(f"   Total Ingresos:     $ {ingresos:,.2f}")
            print(f"   Total Egresos:      $ {abs(egresos):,.2f}")
            print(f"   BALANCE NETO:       $ {balance:,.2f}")
            
            if balance > 0:
                print(f"   Estado:  GANANCIA")
            elif balance < 0:
                print(f"   Estado:  PÉRDIDA")
            else:
                print(f"   Estado:  EQUILIBRIO")
        
        if 'categoría' in self.df.columns:
            cat_mayor_gasto = self.df[self.df['tipo'] == 'EGRESO'].groupby('categoría')['monto'].sum().min()
            print(f"\n   Mayor gasto: {abs(cat_mayor_gasto):,.2f}")
    
    def exportar_pdf_simulado(self):
        """Simula exportación a PDF (descripción)"""
        print("\n Para exportar a PDF, instala reportlab:")
        print("   pip install reportlab")
        print("   Luego extiende este método con generación PDF")

# EJEMPLO DE USO
if __name__ == "__main__":
    print(" Bot de Contabilidad - Módulo Avanzado\n")
    
    # Cargar datos
    try:
        df = pd.read_excel('datos_clientes.xlsx', sheet_name=0)
        df.columns = df.columns.str.lower()
        df['fecha'] = pd.to_datetime(df['fecha'])
        df['mes'] = df['fecha'].dt.to_period('M')
        
        # Crear bot avanzado
        bot_avanzado = BotContabilidadAvanzado(df)
        
        # Ejecutar análisis
        bot_avanzado.generar_resumen_ejecutivo()
        bot_avanzado.generar_analisis_estadistico()
        bot_avanzado.generar_reporte_por_departamento()
        bot_avanzado.generar_tendencias()
        bot_avanzado.detectar_anomalias()
        
        # Ejemplo de filtrado
        print("\n" + "="*70)
        print(" EJEMPLO DE FILTRADO")
        print("="*70)
        
        # Filtrar por categoría
        ventas = bot_avanzado.filtrar_por_categoria("Ventas")
        print(f"\n Transacciones de Ventas: {len(ventas)}")
        
        # Filtrar ingresos
        ingresos = bot_avanzado.filtrar_por_tipo("INGRESO")
        print(f" Total de Ingresos: $ {ingresos['monto'].sum():,.2f}")
        
    except Exception as e:
        print(f" Error: {str(e)}")
        print(" Asegúrate de ejecutar 'crear_datos_ejemplo.py' primero")
