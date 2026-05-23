"""
Script para crear archivo Excel de ejemplo para el Bot de Contabilidad
"""

import pandas as pd
from datetime import datetime, timedelta

# Crear datos de ejemplo
datos = {
    'Fecha': [
        '2024-01-05', '2024-01-08', '2024-01-12', '2024-01-15',
        '2024-02-03', '2024-02-07', '2024-02-10', '2024-02-14',
        '2024-03-01', '2024-03-05', '2024-03-08', '2024-03-12'
    ],
    'Tipo': [
        'INGRESO', 'EGRESO', 'INGRESO', 'EGRESO',
        'INGRESO', 'EGRESO', 'INGRESO', 'EGRESO',
        'INGRESO', 'EGRESO', 'INGRESO', 'EGRESO'
    ],
    'Categoría': [
        'Ventas', 'Salarios', 'Ventas', 'Servicios',
        'Ventas', 'Servicios', 'Consultoría', 'Utilitarios',
        'Ventas', 'Impuestos', 'Consultoría', 'Mantenimiento'
    ],
    'Descripción': [
        'Venta Producto A', 'Pago de nómina', 'Venta Producto B', 'Servicio de Internet',
        'Venta Producto C', 'Servicio de Telecomunicaciones', 'Consultoría 1', 'Pago agua y luz',
        'Venta Producto A', 'Pago de impuestos', 'Consultoría 2', 'Mantenimiento de equipos'
    ],
    'Monto': [
        5000, -3500, 7500, -1200,
        6000, -800, 4500, -500,
        8000, -2000, 5500, -1500
    ],
    'Departamento': [
        'Ventas', 'Recursos Humanos', 'Ventas', 'Operaciones',
        'Ventas', 'Operaciones', 'Consultoría', 'Operaciones',
        'Ventas', 'Finanzas', 'Consultoría', 'Operaciones'
    ]
}

# Crear DataFrame
df = pd.DataFrame(datos)

# Guardar a Excel
archivo_salida = 'datos_clientes.xlsx'
df.to_excel(archivo_salida, index=False, sheet_name='Transacciones')

print(f" Archivo '{archivo_salida}' creado exitosamente!")
print(f"   Total de registros: {len(df)}")
print("\nPrimeras filas del archivo:")
print(df.head())

# Crear un segundo archivo con múltiples hojas
with pd.ExcelWriter('ejemplo_complejo.xlsx', engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Transacciones', index=False)
    
    # Hoja de resumen por categoría
    resumen_cat = df.groupby('Categoría')['Monto'].sum().sort_values(ascending=False)
    resumen_cat.to_excel(writer, sheet_name='Resumen Categorías')
    
    # Hoja de resumen por departamento
    resumen_dept = df.groupby('Departamento')['Monto'].sum().sort_values(ascending=False)
    resumen_dept.to_excel(writer, sheet_name='Resumen Departamentos')

print(f"\n Archivo 'ejemplo_complejo.xlsx' creado con 3 hojas!")
