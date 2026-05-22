import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title='AquaLimpia Dashboard',
    layout='wide'
)

@st.cache_data
def cargar_datos():
    df = pd.read_excel(
        'data/processed/dataset_procesado.xlsx'
    )

    df['fecha_registro'] = pd.to_datetime(
        df['fecha_registro']
    )

    return df

df = cargar_datos()

st.sidebar.title('Filtros')

planta = st.sidebar.selectbox(
    'Seleccione planta',
    ['Todas'] + sorted(df['planta'].unique())
)

if planta != 'Todas':
    df_filtrado = df[df['planta'] == planta]
else:
    df_filtrado = df.copy()

st.title('Dashboard Exploratorio AquaLimpia S. A.')

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    'Cumplimiento (%)',
    round(df_filtrado['cumplimiento_norma'].mean() * 100, 2)
)

col2.metric(
    'DBO salida promedio',
    round(df_filtrado['DBO_salida_mg_L'].mean(), 2)
)

col3.metric(
    'Energía promedio',
    round(df_filtrado['energia_aeracion_kWh'].mean(), 2)
)

col4.metric(
    'Eficiencia promedio (%)',
    round(df_filtrado['eficiencia_remocion_DBO'].mean(), 2)
)

st.subheader('Tendencia temporal DBO salida')

fig_line = px.line(
    df_filtrado,
    x='fecha_registro',
    y='DBO_salida_mg_L',
    color='planta',
    markers=True
)

st.plotly_chart(fig_line, use_container_width=True)

st.subheader('Caudal vs DBO salida')

fig_scatter = px.scatter(
    df_filtrado,
    x='caudal_entrada_m3_d',
    y='DBO_salida_mg_L',
    color='estado_cumplimiento',
    size='energia_aeracion_kWh',
    hover_data=['planta']
)

st.plotly_chart(fig_scatter, use_container_width=True)

st.subheader('Comparación entre plantas')

resumen = df.groupby('planta').agg({
    'DBO_salida_mg_L': 'mean',
    'energia_aeracion_kWh': 'mean',
    'eficiencia_remocion_DBO': 'mean'
}).reset_index()

fig_bar = px.bar(
    resumen,
    x='planta',
    y='DBO_salida_mg_L',
    color='planta'
)

st.plotly_chart(fig_bar, use_container_width=True)

st.subheader('Distribución DBO salida')

fig_hist = px.histogram(
    df_filtrado,
    x='DBO_salida_mg_L',
    nbins=20,
    color='estado_cumplimiento'
)

st.plotly_chart(fig_hist, use_container_width=True)

st.subheader('Datos filtrados')

st.dataframe(df_filtrado)