"""
EJEMPLOS DE USO - Bot de Contabilidad
Diferentes formas de usar el bot
"""

import pandas as pd
from pathlib import Path

# 
# EJEMPLO 1: USO BÁSICO (El más simple)
# 

def ejemplo_basico():
    """Forma más simple de usar el bot"""
    print("\n" + "="*70)
    print("EJEMPLO 1: USO BÁSICO")
    print("="*70)
    
    # Importar la clase (en un archivo separado)
    # from Mi_primer_bot import BotContabilidad
    
    # Este es el código equivalente:
    print(" Importar pandas")
    print(" Leer Excel")
    print(" Validar datos")
    print(" Generar reportes")
    print("\nVer: python Mi_primer_bot.py")

# 
# EJEMPLO 2: PROCESAMIENTO POR LOTES
# 

def ejemplo_procesamiento_lotes():
    """Procesar múltiples archivos Excel"""
    print("\n" + "="*70)
    print("EJEMPLO 2: PROCESAMIENTO POR LOTES")
    print("="*70)
    
    archivos = [
        "datos_clientes.xlsx",
        "ejemplo_complejo.xlsx"
    ]
    
    print("Archivos a procesar:")
    for archivo in archivos:
        if Path(archivo).exists():
            print(f"   {archivo}")
        else:
            print(f"   {archivo} (no encontrado)")
    
    # Código ejemplo:
    """
    for archivo in archivos:
        print(f"Procesando {archivo}...")
        bot = BotContabilidad()
        if bot.leer_excel(archivo):
            bot.validar_datos()
            bot.normalizar_datos()
            bot.generar_reporte()
            bot.exportar_reporte(f"reporte_{archivo[:-5]}.xlsx")
    """

# 
# EJEMPLO 3: ANÁLISIS PERSONALIZADO
# 

def ejemplo_analisis_personalizado():
    """Análisis personalizado de datos"""
    print("\n" + "="*70)
    print("EJEMPLO 3: ANÁLISIS PERSONALIZADO")
    print("="*70)
    
    try:
        df = pd.read_excel('datos_clientes.xlsx')
        
        # Análisis 1: Top gastos
        print("\n TOP 5 MAYORES GASTOS")
        gastos = df[df['Monto'] < 0].nsmallest(5, 'Monto')
        print(gastos[['Categoría', 'Monto', 'Descripción']].to_string())
        
        # Análisis 2: Top ingresos
        print("\n🟢 TOP 5 MAYORES INGRESOS")
        ingresos = df[df['Monto'] > 0].nlargest(5, 'Monto')
        print(ingresos[['Categoría', 'Monto', 'Descripción']].to_string())
        
        # Análisis 3: Ratio ingresos/gastos
        total_ing = df[df['Monto'] > 0]['Monto'].sum()
        total_gas = abs(df[df['Monto'] < 0]['Monto'].sum())
        ratio = total_ing / total_gas if total_gas > 0 else 0
        print(f"\n RATIO INGRESOS/GASTOS: {ratio:.2f}")
        
    except FileNotFoundError:
        print(" Archivo no encontrado. Ejecuta: python crear_datos_ejemplo.py")

# 
# EJEMPLO 4: FILTRADO Y BÚSQUEDA
# 

def ejemplo_filtrado():
    """Filtrado avanzado de datos"""
    print("\n" + "="*70)
    print("EJEMPLO 4: FILTRADO Y BÚSQUEDA")
    print("="*70)
    
    try:
        df = pd.read_excel('datos_clientes.xlsx')
        
        # Filtro 1: Solo transacciones de una categoría
        print("\n1️⃣ Transacciones de Ventas:")
        ventas = df[df['Categoría'] == 'Ventas']
        print(f"   Encontradas: {len(ventas)}")
        print(f"   Total: $ {ventas['Monto'].sum():,.2f}")
        
        # Filtro 2: Por rango de monto
        print("\n2️⃣ Transacciones entre $1000 y $6000:")
        rango = df[(df['Monto'] >= 1000) & (df['Monto'] <= 6000)]
        print(f"   Encontradas: {len(rango)}")
        for idx, row in rango.iterrows():
            print(f"   - {row['Categoría']}: ${row['Monto']}")
        
        # Filtro 3: Búsqueda en texto
        print("\n3️⃣ Búsqueda de 'Venta':")
        búsqueda = df[df['Descripción'].str.contains('Venta', case=False, na=False)]
        print(f"   Encontradas: {len(búsqueda)}")
        
    except FileNotFoundError:
        print(" Archivo no encontrado. Ejecuta: python crear_datos_ejemplo.py")

# 
# EJEMPLO 5: EXPORTACIÓN A DIFERENTES FORMATOS
# 

def ejemplo_exportacion():
    """Exportar datos a diferentes formatos"""
    print("\n" + "="*70)
    print("EJEMPLO 5: EXPORTACIÓN")
    print("="*70)
    
    try:
        df = pd.read_excel('datos_clientes.xlsx')
        
        # Exportar a Excel
        print("\n EXPORTACIÓN A EXCEL")
        df.to_excel('datos_exportados.xlsx', index=False)
        print("    datos_exportados.xlsx")
        
        # Exportar a CSV
        print("\n EXPORTACIÓN A CSV")
        df.to_csv('datos_exportados.csv', index=False)
        print("    datos_exportados.csv")
        
        # Exportar resumen a JSON
        print("\n EXPORTACIÓN A JSON")
        resumen = {
            'total_transacciones': len(df),
            'total_ingresos': float(df[df['Monto'] > 0]['Monto'].sum()),
            'total_egresos': float(df[df['Monto'] < 0]['Monto'].sum()),
        }
        import json
        with open('resumen.json', 'w') as f:
            json.dump(resumen, f, indent=2)
        print("    resumen.json")
        
    except FileNotFoundError:
        print(" Archivo no encontrado. Ejecuta: python crear_datos_ejemplo.py")

# 
# EJEMPLO 6: GRÁFICOS (Require: pip install matplotlib)
# 

def ejemplo_graficos():
    """Generar gráficos de análisis"""
    print("\n" + "="*70)
    print("EJEMPLO 6: GRÁFICOS")
    print("="*70)
    
    try:
        import matplotlib.pyplot as plt
        df = pd.read_excel('datos_clientes.xlsx')
        
        # Gráfico 1: Pie chart de categorías
        fig, ax = plt.subplots(1, 2, figsize=(14, 5))
        
        # Gastos por categoría
        gastos = df[df['Monto'] < 0].groupby('Categoría')['Monto'].sum().abs()
        gastos.plot(kind='pie', ax=ax[0], title='Gastos por Categoría')
        
        # Ingresos por categoría
        ingresos = df[df['Monto'] > 0].groupby('Categoría')['Monto'].sum()
        ingresos.plot(kind='bar', ax=ax[1], title='Ingresos por Categoría')
        
        plt.tight_layout()
        plt.savefig('analisis_graficos.png')
        print("    Gráficos guardados en: analisis_graficos.png")
        
    except ImportError:
        print("    matplotlib no instalado")
        print("   Instala con: pip install matplotlib")
    except FileNotFoundError:
        print(" Archivo no encontrado. Ejecuta: python crear_datos_ejemplo.py")

# 
# EJEMPLO 7: VALIDACIÓN PERSONALIZADA
# 

def ejemplo_validacion():
    """Validaciones personalizadas"""
    print("\n" + "="*70)
    print("EJEMPLO 7: VALIDACIÓN PERSONALIZADA")
    print("="*70)
    
    try:
        df = pd.read_excel('datos_clientes.xlsx')
        
        print("\n VALIDACIONES REALIZADAS")
        
        # Validación 1: Estructura
        columnas_requeridas = ['Fecha', 'Tipo', 'Categoría', 'Monto']
        print(f"1. Columnas requeridas: {all(col in df.columns for col in columnas_requeridas)} ")
        
        # Validación 2: Montos numéricos
        montos_validos = pd.to_numeric(df['Monto'], errors='coerce').notna().all()
        print(f"2. Montos son numéricos: {montos_validos} ")
        
        # Validación 3: Tipos válidos
        tipos_validos = df['Tipo'].isin(['INGRESO', 'EGRESO']).all()
        print(f"3. Tipos válidos (INGRESO/EGRESO): {tipos_validos} ")
        
        # Validación 4: Sin datos vacíos críticos
        sin_vacios = not df[columnas_requeridas].isnull().any().any()
        print(f"4. Sin datos vacíos críticos: {sin_vacios} ")
        
        # Validación 5: Balance correcto
        balance = df['Monto'].sum()
        print(f"5. Balance total: ${balance:,.2f} ")
        
    except FileNotFoundError:
        print(" Archivo no encontrado. Ejecuta: python crear_datos_ejemplo.py")

# 
# EJEMPLO 8: AUTOMACIÓN (Schedule)
# 

def ejemplo_automacion():
    """Ejecutar el bot automáticamente (requiere schedule)"""
    print("\n" + "="*70)
    print("EJEMPLO 8: AUTOMACIÓN CON SCHEDULE")
    print("="*70)
    
    print("""
Para automatizar el bot cada día:

pip install schedule

Código:
    import schedule
    import time
    
    def ejecutar_bot():
        os.system('python Mi_primer_bot.py')
    
    schedule.every().day.at("09:00").do(ejecutar_bot)
    
    while True:
        schedule.run_pending()
        time.sleep(60)
    
Ejecuta: python automacion.py
    """)

# 
# EJECUTAR TODOS LOS EJEMPLOS
# 

if __name__ == "__main__":
    print("\n" + "="*70)
    print(" EJEMPLOS DE USO - Bot de Contabilidad")
    print("="*70)
    
    # Ejecutar ejemplos
    ejemplo_basico()
    ejemplo_procesamiento_lotes()
    ejemplo_analisis_personalizado()
    ejemplo_filtrado()
    ejemplo_exportacion()
    ejemplo_graficos()
    ejemplo_validacion()
    ejemplo_automacion()
    
    print("\n" + "="*70)
    print(" Consulta el archivo README.md para más información")
    print("="*70)
