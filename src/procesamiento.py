import pandas as pd

# Cargar datos
ruta = 'data/raw/dataset_set_A_aguas_residuales.xlsx'
df = pd.read_excel(ruta)

# Conversión de fecha
df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])

# Métricas derivadas
df['eficiencia_remocion_DBO'] = (
    (df['DBO_entrada_mg_L'] - df['DBO_salida_mg_L'])
    / df['DBO_entrada_mg_L']
) * 100

df['estado_cumplimiento'] = df['cumplimiento_norma'].map({
    1: 'Cumple',
    0: 'Incumple'
})

# Resumen por planta
resumen = df.groupby('planta').agg({
    'DBO_salida_mg_L': 'mean',
    'energia_aeracion_kWh': 'mean',
    'eficiencia_remocion_DBO': 'mean',
    'cumplimiento_norma': 'mean'
}).round(2)

print(resumen)

# Exportar dataset procesado
df.to_excel(
    'data/processed/dataset_procesado.xlsx',
    index=False
)

print('Dataset procesado correctamente')