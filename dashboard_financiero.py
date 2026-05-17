import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuración de la página
st.set_page_config(page_title="Control Financiero Personal", layout="wide")

st.title("📊 Dashboard Financiero Interactivo 2026")
st.markdown("---")

# --- DATOS EXTRAÍDOS DE TUS SHEETS ---
# Histórico (Neto Real Anual)
hist_data = pd.DataFrame({
    "Año": [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    "Neto": [4795.56, 4282.08, 3093.47, 2811.36, 1225.41, 1423.85, 2554.40, 2307.74, 2831.95, 2824.23, 2900.50, 3150.00]
})

# Navegación lateral
menu = st.sidebar.radio("Secciones", ["Evolución Histórica", "Presupuesto 2026", "Créditos y Ahorro"])

if menu == "Evolución Histórica":
    st.header("📈 Análisis de Ingreso Neto (2014 - 2026)")
    fig_hist = px.area(hist_data, x="Año", y="Neto", title="Tendencia de Ingreso Neto Real Anual",
                       labels={"Neto": "Dólares ($)"}, color_discrete_sequence=['#2E86C1'])
    st.plotly_chart(fig_hist, use_container_width=True)
    
    st.info("💡 Se observa una recuperación sostenida desde el año 2021 tras el ajuste de 2018.")

elif menu == "Presupuesto 2026":
    st.header("📅 Planificación Anual 2026")
    c1, c2, c3 = st.columns(3)
    c1.metric("Ingresos Totales", "$ 5,976.82")
    c2.metric("Egresos Totales", "$ 5,913.86")
    c3.metric("Margen Libre", "$ 62.96", delta="Positivo")

    col_izq, col_der = st.columns(2)
    with col_izq:
        # Datos de Ingresos 2026
        df_ing = pd.DataFrame({"Rubro": ["Sueldo", "Préstamos", "Décimos/Vacaciones", "Otros"], 
                               "Monto": [3249.9, 880, 1003.37, 843.55]})
        st.plotly_chart(px.pie(df_ing, values="Monto", names="Rubro", hole=0.5, title="Origen de Ingresos"), use_container_width=True)
    
    with col_der:
        # Datos de Egresos 2026
        df_egr = pd.DataFrame({"Rubro": ["Alimentación", "Créditos", "IESS", "Servicios", "Otros"], 
                               "Monto": [1632, 1829.52, 283.5, 294.31, 1874.53]})
        st.plotly_chart(px.pie(df_egr, values="Monto", names="Rubro", hole=0.5, title="Distribución de Gastos"), use_container_width=True)

elif menu == "Créditos y Ahorro":
    st.header("🎯 Metas y Pasivos")
    
    # Sección de Créditos
    st.subheader("💳 Créditos BIESS - Saldo a Abril 2026")
    creditos = pd.DataFrame({
        "Crédito": ["Quirografario 1 ($500)", "Quirografario 2 ($900)", "Quirografario 3 ($820)"],
        "Saldo Pendiente": [423.97, 900.00, 691.55],
        "Progreso Pago": [0.183, 0.0, 0.22]
    })
    
    # Mostrar tabla con formato
    st.table(creditos.style.format({"Progreso Pago": "{:.1%}"}))
    
    # Sección de Ahorro
    st.markdown("---")
    st.subheader("💰 Meta de Ahorro de 100 Días")
    ahorrado = 123.00
    meta = 500.00 # Meta estimada
    interes = 6.15
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Total Ahorrado", f"$ {ahorrado}", f"+$ {interes} interés")
        st.progress(ahorrado/meta)
        st.caption(f"Progreso: {ahorrado/meta:.1%} de la meta de $ {meta}")
    with col_b:
        st.success("✅ Has mantenido depósitos constantes de $20 mensuales desde febrero.")

st.sidebar.markdown("---")
st.sidebar.caption("Datos actualizados según registros de Mayo 2026")
