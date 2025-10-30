# Dashboard principal con Streamlit

import streamlit as st
from componentes.header import render_header
from componentes.estado_panel import render_estado_panel
from componentes.graficos import render_graficos

# ------------------------------
# Configuración general del dashboard
# ------------------------------
st.set_page_config(
    page_title="Dashboard IoT + ML — Microred Inteligente",
    page_icon="🌞",
    layout="wide"
)

# ------------------------------
# Estructura principal
# ------------------------------
def main():
    # Cabecera
    render_header()

    # Panel de estado (sistema, batería, control)
    render_estado_panel()

    # Gráficos principales (potencia, irradiancia, predicción)
    render_graficos()

if __name__ == "__main__":
    main()
