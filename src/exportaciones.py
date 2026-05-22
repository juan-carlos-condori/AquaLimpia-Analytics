import pandas as pd

df = pd.read_excel('data/processed/dataset_procesado.xlsx')

# Operaciones
operaciones = df[[
    'fecha_registro',
    'planta',
    'caudal_entrada_m3_d',
    'DBO_entrada_mg_L',
    'DBO_salida_mg_L',
    'energia_aeracion_kWh',
    'lodos_generados_kg_d',
    'eficiencia_remocion_DBO'
]]

operaciones.to_excel(
    'data/processed/salida_operaciones.xlsx',
    index=False
)

# Gestión Ambiental
ambiental = df[[
    'fecha_registro',
    'planta',
    'DBO_salida_mg_L',
    'cumplimiento_norma',
    'estado_cumplimiento'
]]

ambiental.to_excel(
    'data/processed/salida_gestion_ambiental.xlsx',
    index=False
)

print('Archivos exportados correctamente')