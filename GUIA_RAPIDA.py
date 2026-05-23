"""
GUÍA RÁPIDA - Bot de Contabilidad Robusto
==========================================

 INICIO RÁPIDO (5 minutos)

1️⃣ INSTALAR DEPENDENCIAS
   pip install pandas openpyxl

2️⃣ CREAR DATOS DE EJEMPLO
   python crear_datos_ejemplo.py
   
   Esto genera:
   - datos_clientes.xlsx (12 transacciones de ejemplo)
   - ejemplo_complejo.xlsx (3 hojas diferentes)

3️⃣ EJECUTAR BOT PRINCIPAL
   python Mi_primer_bot.py
   
   Salida:
   - Reporte en consola 
   - reporte_contable.xlsx (con 3 hojas) 

4️⃣ EJECUTAR FUNCIONALIDADES AVANZADAS (opcional)
   python funcionalidades_avanzadas.py
   
   Analiza:
   - Resumen ejecutivo
   - Estadísticas
   - Reporte por departamento
   - Tendencias mensuales
   - Detección de anomalías



 ARCHIVOS CREADOS

 Mi_primer_bot.py               EJECUTAR ESTO
    Bot principal - lee Excel, valida y genera reportes

 funcionalidades_avanzadas.py   MÓDULO AVANZADO
    Análisis estadístico, filtros, tendencias

 crear_datos_ejemplo.py         GENERADOR DE DATOS
    Crea archivos Excel de prueba

 README.md                       DOCUMENTACIÓN
    Guía completa de uso

 datos_clientes.xlsx            DATOS DE ENTRADA
    Archivo Excel para procesar

 reporte_contable.xlsx          REPORTE DE SALIDA
    Generado automáticamente por el bot

 ejemplo_complejo.xlsx          DATOS COMPLEJOS
     Ejemplo con múltiples hojas



 CASOS DE USO

USE CASE 1: Procesamiento simple
   - Preparar Excel con datos contables
   - python Mi_primer_bot.py
   - Revisar reporte_contable.xlsx

USE CASE 2: Análisis avanzado
   - python funcionalidades_avanzadas.py
   - Obtener estadísticas y tendencias
   - Detectar anomalías automáticamente

USE CASE 3: Generar datos de prueba
   - python crear_datos_ejemplo.py
   - Usar datos_clientes.xlsx como base
   - Personalizar según necesidades



 FORMATO DE DATOS REQUERIDO

Archivo Excel debe tener columnas:
 Fecha        (formato: YYYY-MM-DD o DD/MM/YYYY)
 Tipo         (INGRESO o EGRESO)
 Categoría    (cualquier texto)
 Monto        (números positivos o negativos)
 Descripción  (opcional)
 Departamento (opcional)

Ejemplo:

 Fecha        Tipo    Categoría Monto  

 2024-01-05   INGRESO Ventas    5000   
 2024-01-08   EGRESO  Salarios -3500   
 2024-01-12   INGRESO Ventas    7500   




️ PERSONALIZACIÓN

CAMBIAR ARCHIVO DE ENTRADA:
   Editar Mi_primer_bot.py línea ~178:
   archivo = "tu_archivo.xlsx"

CAMBIAR NOMBRE DE SALIDA:
   Editar Mi_primer_bot.py línea ~185:
   bot.exportar_reporte("mi_reporte.xlsx")

LEER HOJA ESPECÍFICA:
   Editar método leer_excel():
   self.df = pd.read_excel(archivo, sheet_name='MiHoja')



 SALIDA DEL BOT

1. CONSOLA
    Validación de datos
    Resumen financiero
    Desglose por categoría
    Desglose por mes
    Diagnóstico

2. EXCEL (reporte_contable.xlsx)
   Hoja 1: Transacciones (datos normalizados)
   Hoja 2: Resumen por Categoría (tabla pivot)
   Hoja 3: Resumen por Mes (análisis temporal)



 SOLUCIÓN DE PROBLEMAS

Problema: "Archivo no encontrado"
Solución: Verifica que datos_clientes.xlsx esté en la carpeta

Problema: "Columna no encontrada"
Solución: Revisa nombres de columnas en el Excel
         El bot busca variantes (fecha, date, día)

Problema: "Error al procesar montos"
Solución: Asegúrate que Monto son números, no texto
         Sin símbolos de moneda ($ o €)

Problema: "openpyxl no instalado"
Solución: pip install openpyxl



 TIPS Y TRUCOS

 Ejecuta crear_datos_ejemplo.py primero para entender formato
 Revisa reporte_contable.xlsx para ver estructura de salida
 Usa funcionalidades_avanzadas.py para análisis profundo
 Las columnas opcionales (Descripción, Departamento) se procesan automáticamente
 Conserva los nombres de columnas consistentes



 CONTACTO Y SOPORTE

Si necesitas help:
1. Revisa README.md para documentación completa
2. Mira comentarios en el código (muy detallados)
3. Prueba con datos_clientes.xlsx como ejemplo
4. Consulta la sección de diagnóstico del bot



 PRÓXIMAS MEJORAS POSIBLES

- Exportación a PDF con gráficos
- Dashboard web (con Flask)
- Integración con bases de datos
- API REST
- Procesamiento de múltiples archivos
- Validaciones más complejas
- Machine Learning para detección de fraude



¡LISTO PARA USAR! 

Ejecuta: python Mi_primer_bot.py
"""

print(__doc__)
