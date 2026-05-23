# Bot de Contabilidad Robusto

##  Descripción

Bot automatizado para leer archivos Excel complejos y generar reportes contables profesionales. Perfecto para proyectos de contabilidad, análisis financiero y automatización de procesos.

##  Características Principales

-  **Lectura robusta de Excel**: Detecta múltiples hojas y maneja errores elegantemente
-  **Validación automática**: Verifica estructura de datos y detecta problemas
-  **Normalización de datos**: Estandariza nombres de columnas y tipos de datos
-  **Reportes profesionales**: 
  - Resumen financiero (Ingresos, Egresos, Balance)
  - Desglose por categoría
  - Desglose por período/mes
  - Exportación a Excel con múltiples hojas
-  **Manejo robusto de errores**: Mensajes claros y diagnóstico completo

##  Uso Rápido

### 1. Preparar tus datos

El bot espera un archivo Excel con las siguientes columnas (puede ser en cualquier idioma):

```
Fecha          → Tipo de dato: Date
Tipo           → Tipo de dato: Text (INGRESO o EGRESO)
Categoría      → Tipo de dato: Text
Monto          → Tipo de dato: Numeric
Descripción    → Tipo de dato: Text (opcional)
Departamento   → Tipo de dato: Text (opcional)
```

### 2. Crear archivo de datos (opcional)

Si no tienes datos, ejecuta el script de ejemplo:
```bash
python crear_datos_ejemplo.py
```

Esto crea dos archivos:
- `datos_clientes.xlsx` - Archivo simple con 12 transacciones
- `ejemplo_complejo.xlsx` - Archivo con 3 hojas diferentes

### 3. Ejecutar el bot

```bash
python Mi_primer_bot.py
```

El bot automáticamente:
1. Lee `datos_clientes.xlsx`
2. Valida los datos
3. Normaliza las columnas
4. Genera reportes en consola
5. Exporta todo a `reporte_contable.xlsx`

##  Salida del Bot

### Consola
```
 RESUMEN FINANCIERO
   Ingresos:  $ 36,500.00
   Egresos:   $ -9,500.00
   Balance:   $ 46,000.00

 DESGLOSE POR CATEGORÍA
 DESGLOSE POR MES
 PRIMERAS TRANSACCIONES
```

### Excel (reporte_contable.xlsx)
- **Hoja 1**: Transacciones normalizadas
- **Hoja 2**: Resumen por Categoría
- **Hoja 3**: Resumen por Mes

##  Personalización

### Cambiar archivo de entrada
En `Mi_primer_bot.py`, línea 178:
```python
archivo = "tu_archivo.xlsx"
```

### Cambiar nombre del reporte
En `Mi_primer_bot.py`, línea 185:
```python
bot.exportar_reporte("mi_reporte.xlsx")
```

### Leer hoja específica
En el método `leer_excel()`, cambia `sheet_name=0`:
```python
self.df = pd.read_excel(archivo, sheet_name='NombreDeLaHoja')
```

##  Dependencias

```bash
pip install pandas openpyxl
```

##  Estructura de archivos

```
botautomati/
 Mi_primer_bot.py           # Bot principal (ejecutar esto)
 crear_datos_ejemplo.py      # Genera archivos de ejemplo
 datos_clientes.xlsx         # Datos de entrada
 ejemplo_complejo.xlsx       # Datos complejos
 reporte_contable.xlsx       # Salida del bot
 README.md                   # Este archivo
```

##  Casos de Uso

1. **Contabilidad Empresarial**: Procesar transacciones mensuales
2. **Análisis Financiero**: Generar reportes por período
3. **Auditoría**: Validar y documentar datos
4. **Automatización**: Procesamiento batch de múltiples archivos
5. **Business Intelligence**: Base para dashboards y análisis

## ️ Columnas Soportadas (flexible)

El bot reconoce variantes de nombres:

| Columna | Variantes reconocidas |
|---------|----------------------|
| Fecha | fecha, date, día |
| Tipo | tipo, type, transacción |
| Categoría | categoría, categoria, category, concepto |
| Monto | monto, amount, valor, cantidad, total |
| Descripción | descripción, descripcion, description, concepto |

##  Diagnóstico

El bot muestra automáticamente:
- Número de errores encontrados
- Advertencias (columnas faltantes, datos vacíos)
- Estado de validación

##  Ejemplo de Datos

```csv
Fecha       | Tipo   | Categoría    | Monto  | Descripción
2024-01-05  | INGRESO| Ventas       | 5000   | Venta Producto A
2024-01-08  | EGRESO | Salarios     |-3500   | Pago de nómina
2024-02-03  | INGRESO| Ventas       | 6000   | Venta Producto C
```

##  Validaciones Automáticas

-  Archivo existe
-  Columnas requeridas presentes
-  Datos faltantes detectados
-  Tipos de datos correctos
-  Montos convertibles a números
-  Fechas en formato válido

##  Consejos

- Mantén los nombres de columnas claros y consistentes
- Usa "INGRESO" y "EGRESO" para el tipo (sin tildes)
- Las fechas pueden ser en formato DD/MM/YYYY o YYYY-MM-DD
- Deja campos opcionales vacíos si no los necesitas
- Ejecuta primero con `crear_datos_ejemplo.py` para entender el formato

##  Soporte

Si hay errores:
1. Verifica que el archivo Excel existe
2. Revisa que las columnas tengan nombres válidos
3. Asegúrate que los montos sean números (sin símbolos de moneda)
4. Mira el diagnóstico al final de la ejecución

---

**Versión**: 2.0  
**Última actualización**: Mayo 2026  
**Autor**: Bot de Contabilidad
