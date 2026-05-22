import pandas as pd

# =========================================
# Eficiencia de remoción DBO
# =========================================

def calcular_eficiencia_dbo(df):

    df['eficiencia_remocion_DBO'] = (
        (
            df['DBO_entrada_mg_L']
            - df['DBO_salida_mg_L']
        )
        /
        df['DBO_entrada_mg_L']
    ) * 100

    return df

# =========================================
# Clasificación cumplimiento
# =========================================

def clasificar_cumplimiento(df):

    df['estado_cumplimiento'] = df[
        'cumplimiento_norma'
    ].map({
        1: 'Cumple',
        0: 'Incumple'
    })

    return df

# =========================================
# KPI cumplimiento
# =========================================

def calcular_kpi_cumplimiento(df):

    return round(
        df['cumplimiento_norma'].mean() * 100,
        2
    )

# =========================================
# KPI DBO promedio
# =========================================

def calcular_dbo_promedio(df):

    return round(
        df['DBO_salida_mg_L'].mean(),
        2
    )