import re
import os

archivos = [
    'Mi_primer_bot.py',
    'funcionalidades_avanzadas.py',
    'crear_datos_ejemplo.py',
    'EJEMPLOS_DE_USO.py',
    'GUIA_RAPIDA.py',
    'README.md',
    'RESUMEN_PROYECTO.md'
]

emoji_pattern = re.compile('[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF\U00002500-\U00002BEF\U0001F900-\U0001F9FF]', flags=re.UNICODE)

for archivo in archivos:
    if os.path.exists(archivo):
        with open(archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
        
        contenido_limpio = emoji_pattern.sub('', contenido)
        
        with open(archivo, 'w', encoding='utf-8') as f:
            f.write(contenido_limpio)
        
        print(f'Emojis removidos de: {archivo}')

print("\nCompletado: Todos los emojis han sido removidos.")
