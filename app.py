import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# EAFIT Parking - Prototipo E1 + Estrategia Integral D
# Para ejecutar:
#   pip install streamlit pandas plotly
#   python -m streamlit run app.py
# ============================================================

st.set_page_config(page_title="EAFIT Parking", page_icon="🚗", layout="wide")

# ============================================================
# DATOS BASE
# ============================================================

CAPACIDAD_CARROS = 931
CAPACIDAD_MOTOS = 440
CAPACIDAD_TOTAL = CAPACIDAD_CARROS + CAPACIDAD_MOTOS

TARIFA_CARRO = 8700
TARIFA_MOTO_ACTUAL = 4300
TARIFA_MOTO_PROMEDIO = 7000
TARIFA_SITVA = 3820

TARIFA_DOCENTES_ADMIN = 5000
TARIFA_POSGRADO = 7000
TARIFA_PREGRADO = 8000
TARIFA_CONTRATISTAS = 9000

DIAS_MES = 24
DIAS_HABILES_RECAUDO = 22
VIAJES_SITVA_DIA = 2

HORA_PICO = "6:00 a.m."
HORA_VALLE = "Después de las 7:00 p.m."
HORARIO_PARQUEADERO = "5:00 a.m. a 10:00 p.m."

# Datos de ocupación general E1
OCUPACION_PICO = 109
OCUPACION_OPERATIVA = min(OCUPACION_PICO, 100)
SOBREDEMANDA = max(OCUPACION_PICO - 100, 0)
DEMANDA_ESTIMADA = round(CAPACIDAD_TOTAL * (OCUPACION_PICO / 100))
EXCESO_VEHICULOS = max(DEMANDA_ESTIMADA - CAPACIDAD_TOTAL, 0)

# Datos actualizados de la Sección D
MOTOS_PROMEDIO_DIA_2026 = 438
FLEXIBILIDAD_MODAL_GLOBAL = 49
FLEXIBILIDAD_MODAL_CONTRATISTAS = 66.7

CAMBIO_MODAL_CONSERVADOR = 0.10
CAMBIO_MODAL_OPTIMISTA_MIN = 0.20
CAMBIO_MODAL_OPTIMISTA_MAX = 0.30

RECAUDO_MENSUAL_D1 = MOTOS_PROMEDIO_DIA_2026 * TARIFA_MOTO_PROMEDIO * DIAS_HABILES_RECAUDO

BENEFICIARIOS_INICIALES_MB = 150
MOBILITY_BUDGET_PROMEDIO = 100000
COSTO_MENSUAL_D2 = BENEFICIARIOS_INICIALES_MB * MOBILITY_BUDGET_PROMEDIO
BALANCE_D1_D2 = RECAUDO_MENSUAL_D1 - COSTO_MENSUAL_D2

GASTO_MENSUAL_CARRO = TARIFA_CARRO * DIAS_MES
GASTO_MENSUAL_MOTO_ACTUAL = TARIFA_MOTO_ACTUAL * DIAS_MES
GASTO_MENSUAL_MOTO_PROMEDIO = TARIFA_MOTO_PROMEDIO * DIAS_MES
GASTO_MENSUAL_SITVA = TARIFA_SITVA * VIAJES_SITVA_DIA * DIAS_MES

# ============================================================
# TABLAS DEL PROTOTIPO
# ============================================================

horas = [
    "5:00 a.m.", "6:00 a.m.", "7:00 a.m.", "8:00 a.m.", "9:00 a.m.",
    "10:00 a.m.", "11:00 a.m.", "12:00 p.m.", "1:00 p.m.", "2:00 p.m.",
    "3:00 p.m.", "4:00 p.m.", "5:00 p.m.", "6:00 p.m.", "7:00 p.m.",
    "8:00 p.m.", "9:00 p.m.", "10:00 p.m."
]

ocupacion_horas = pd.DataFrame({
    "Hora": horas,
    "Ocupación (%)": [
        72, 109, 98, 92, 86,
        78, 70, 66, 63, 58,
        52, 48, 43, 38, 30,
        24, 18, 10
    ]
})

ocupacion_parqueaderos = pd.DataFrame({
    "Hora": horas,
    "Guayabos": [84, 100, 98, 94, 88, 81, 75, 70, 66, 61, 55, 50, 44, 38, 31, 24, 17, 9],
    "Sur": [79, 100, 96, 91, 85, 78, 72, 66, 60, 55, 49, 43, 37, 32, 26, 20, 14, 8],
    "Profesores": [68, 100, 93, 89, 83, 77, 71, 65, 59, 54, 48, 42, 36, 30, 25, 19, 13, 7],
    "Idiomas": [63, 100, 90, 85, 79, 73, 67, 61, 55, 50, 44, 39, 34, 29, 23, 18, 12, 6],
    "Motos": [86, 100, 99, 95, 90, 84, 78, 73, 68, 63, 57, 52, 46, 40, 34, 28, 20, 12]
})

capacidad_df = pd.DataFrame({
    "Parqueadero": ["Guayabos", "Sur", "Profesores", "Idiomas", "Motos"],
    "Tipo": ["Carro", "Carro", "Carro", "Carro", "Moto"],
    "Capacidad": [249, 178, 78, 426, 440]
})

historial = pd.DataFrame({
    "Fecha": ["06/05/2026", "07/05/2026", "08/05/2026", "09/05/2026", "11/05/2026", "12/05/2026"],
    "Ingreso": ["5:55 a.m.", "6:10 a.m.", "7:20 a.m.", "6:05 a.m.", "8:30 a.m.", "7:00 p.m."],
    "Salida": ["12:10 p.m.", "1:15 p.m.", "12:40 p.m.", "11:50 a.m.", "2:00 p.m.", "9:20 p.m."],
    "Vehículo": ["Carro", "Carro", "Moto", "Carro", "Moto", "Carro"],
    "Parqueadero": ["Sur", "Guayabos", "Motos", "Profesores", "Motos", "Idiomas"],
    "Tarifa": [TARIFA_CARRO, TARIFA_CARRO, TARIFA_MOTO_PROMEDIO, TARIFA_CARRO, TARIFA_MOTO_PROMEDIO, TARIFA_CARRO],
    "Estado": ["Finalizado", "Finalizado", "Finalizado", "Finalizado", "Finalizado", "Finalizado"]
})

tarifas_segmento_df = pd.DataFrame({
    "Segmento de usuario": [
        "Personas con movilidad reducida, servicios de emergencia y usuarios críticos",
        "Docentes y administrativos con baja accesibilidad SITVA",
        "Estudiantes de posgrado",
        "Estudiantes de pregrado con buena accesibilidad SITVA",
        "Contratistas con alta flexibilidad modal"
    ],
    "Nivel de prioridad": ["Alta", "Media-alta", "Media", "Baja", "Baja"],
    "Tarifa diaria propuesta": [
        "Exentos o tarifa mínima",
        "$5.000",
        "$7.000",
        "$8.000",
        "$9.000"
    ]
})

escenarios_df = pd.DataFrame({
    "Escenario": ["Conservador", "Optimista bajo", "Optimista alto"],
    "Cambio modal esperado": ["10%", "20%", "30%"],
    "Motos/día estimadas": [
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_CONSERVADOR)),
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_OPTIMISTA_MIN)),
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_OPTIMISTA_MAX))
    ],
    "Recaudo mensual estimado": [
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_CONSERVADOR)) * TARIFA_MOTO_PROMEDIO * DIAS_HABILES_RECAUDO,
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_OPTIMISTA_MIN)) * TARIFA_MOTO_PROMEDIO * DIAS_HABILES_RECAUDO,
        round(MOTOS_PROMEDIO_DIA_2026 * (1 - CAMBIO_MODAL_OPTIMISTA_MAX)) * TARIFA_MOTO_PROMEDIO * DIAS_HABILES_RECAUDO
    ]
})

mobility_segmento_df = pd.DataFrame({
    "Segmento beneficiario": ["Contratistas", "Estudiantes de pregrado", "Estudiantes de posgrado"],
    "Valor mensual propuesto": ["$120.000", "$80.000", "$100.000"],
    "Prioridad del incentivo": ["Alta", "Alta", "Media"]
})

prioridad_df = pd.DataFrame({
    "Nivel de prioridad": ["Alta", "Media-alta", "Media", "Baja", "Baja"],
    "Usuarios incluidos": [
        "Personas con movilidad reducida, servicios de emergencia y usuarios críticos",
        "Docentes y administrativos de zonas periféricas con baja accesibilidad SITVA",
        "Estudiantes de posgrado",
        "Estudiantes de pregrado con buena accesibilidad al corredor Metro-Aguacatala",
        "Contratistas con alta flexibilidad modal"
    ],
    "Justificación": [
        "Necesidad funcional crítica y baja posibilidad de cambio modal",
        "Mayores tiempos de viaje y menor cobertura de transporte público",
        "Flexibilidad modal intermedia y uso frecuente de vehículo particular",
        "Alta sensibilidad al precio y mejores alternativas sostenibles",
        "Mayor probabilidad de cambio modal según TyMUS"
    ],
    "Tarifa propuesta": ["Exentos o tarifa mínima", "$5.000", "$7.000", "$8.000", "$9.000"],
    "Relación con Mobility Budget": ["No prioritario", "Acceso parcial", "Sí aplica", "Sí aplica", "Prioritario"]
})

f123_df = pd.DataFrame({
    "Herramienta": ["F1", "F2", "F3"],
    "Nombre": ["Tarifa diferenciada moto", "Mobility Budget", "Prioridad de acceso"],
    "Función": [
        "Desincentiva el uso de moto en segmentos con alternativas sostenibles",
        "Financia el cambio modal hacia SITVA, bicicleta, caminata o micromovilidad",
        "Asigna cupos según necesidad funcional, accesibilidad y flexibilidad modal"
    ],
    "Indicadores de monitoreo": [
        "Ocupación, recaudo, tarifa por segmento y reducción de motos",
        "Beneficiarios, costo mensual, renuncias al cupo y uso del incentivo",
        "Usuarios por prioridad, acceso condicionado y cupos liberados"
    ]
})

# ============================================================
# ESTILOS
# ============================================================

st.markdown("""
<style>
    .main { background-color: #f7faf8; }
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    .top-title { font-size: 2.3rem; font-weight: 800; color: #113d2c; margin-bottom: 0.2rem; }
    .subtitle { font-size: 1rem; color: #56645e; margin-bottom: 1.2rem; }
    .metric-card { background: white; border-radius: 18px; padding: 22px; border: 1px solid #e7eee9; box-shadow: 0 4px 16px rgba(20, 60, 40, 0.06); min-height: 130px; }
    .metric-label { font-size: 0.9rem; color: #607169; margin-bottom: 8px; }
    .metric-value { font-size: 2rem; font-weight: 800; color: #0b6b43; }
    .metric-warning { font-size: 2rem; font-weight: 800; color: #c0392b; }
    .small-text { color: #6c7a74; font-size: 0.9rem; }
    .info-box { background: #eaf7ef; border: 1px solid #cdebd8; border-radius: 18px; padding: 18px 22px; color: #16462f; margin-top: 12px; margin-bottom: 16px; }
    .danger-box { background: #fff0ed; border: 1px solid #ffd1c7; border-radius: 18px; padding: 18px 22px; color: #7a2519; margin-top: 12px; margin-bottom: 16px; }
    .section-card { background: white; border-radius: 18px; padding: 24px; border: 1px solid #e7eee9; box-shadow: 0 4px 16px rgba(20, 60, 40, 0.05); margin-bottom: 18px; }
    div[data-testid="stSidebar"] { background: #123c2b; }
    div[data-testid="stSidebar"] * { color: white; }
    .sidebar-title { font-size: 1.55rem; font-weight: 800; color: white; margin-bottom: 4px; }
    .sidebar-subtitle { font-size: 0.9rem; color: #cdebd8; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# FUNCIONES
# ============================================================

def money(value):
    return "${:,.0f}".format(value).replace(",", ".")

def page_header(title, subtitle):
    st.markdown(f"<div class='top-title'>{title}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='subtitle'>{subtitle}</div>", unsafe_allow_html=True)

def metric_card(label, value, note="", warning=False):
    value_class = "metric-warning" if warning else "metric-value"
    st.markdown(
        f"""
        <div class='metric-card'>
            <div class='metric-label'>{label}</div>
            <div class='{value_class}'>{value}</div>
            <div class='small-text'>{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def datos_hora(hora):
    ocupacion_general = int(ocupacion_horas.loc[ocupacion_horas["Hora"] == hora, "Ocupación (%)"].iloc[0])
    zonas = ocupacion_parqueaderos[ocupacion_parqueaderos["Hora"] == hora].melt(
        id_vars="Hora",
        var_name="Parqueadero",
        value_name="Ocupación (%)"
    )
    resumen = zonas.merge(capacidad_df, on="Parqueadero", how="left")
    resumen["Cupos ocupados"] = (resumen["Capacidad"] * resumen["Ocupación (%)"] / 100).round().astype(int)
    resumen["Cupos disponibles"] = (resumen["Capacidad"] - resumen["Cupos ocupados"]).clip(lower=0).astype(int)
    resumen["Estado"] = resumen["Ocupación (%)"].apply(
        lambda x: "Disponible" if x < 85 else ("Alta ocupación" if x < 100 else "Lleno")
    )
    cupos_disponibles = int(resumen["Cupos disponibles"].sum())
    sobredemanda = max(ocupacion_general - 100, 0)
    demanda = round(CAPACIDAD_TOTAL * (ocupacion_general / 100))
    exceso = max(demanda - CAPACIDAD_TOTAL, 0)
    return ocupacion_general, resumen, cupos_disponibles, sobredemanda, demanda, exceso

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("<div class='sidebar-title'>🚗 EAFIT Parking</div>", unsafe_allow_html=True)
    st.markdown("<div class='sidebar-subtitle'>E1 + Estrategia integral D</div>", unsafe_allow_html=True)

    pagina = st.radio(
        "Navegación",
        [
            "Inicio",
            "Tarifa F1",
            "Mobility Budget F2",
            "Prioridad F3",
            "Monitoreo integral",
            "Historial",
            "Comparativa SITVA",
            "Datos del sistema"
        ]
    )

    st.markdown("---")
    st.markdown("**Datos clave**")
    st.write(f"Capacidad motos: **{CAPACIDAD_MOTOS} cupos**")
    st.write(f"Motos promedio/día: **{MOTOS_PROMEDIO_DIA_2026}**")
    st.write(f"Tarifa promedio: **{money(TARIFA_MOTO_PROMEDIO)}**")
    st.write(f"Recaudo D1: **{money(RECAUDO_MENSUAL_D1)}**")
    st.write(f"Costo D2: **{money(COSTO_MENSUAL_D2)}**")

# ============================================================
# PÁGINAS
# ============================================================

if pagina == "Inicio":
    page_header(
        "Estado del parqueadero y estrategia integral",
        "Consulta de ocupación, disponibilidad y relación con F1, F2 y F3."
    )

    hora_seleccionada = st.select_slider(
        "Selecciona la hora de consulta",
        options=horas,
        value="6:00 a.m."
    )

    ocupacion_general, resumen, cupos_disponibles, sobredemanda, demanda, exceso = datos_hora(hora_seleccionada)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Ocupación general", f"{ocupacion_general}%", f"Consulta: {hora_seleccionada}", warning=ocupacion_general >= 100)
    with c2:
        metric_card("Sobredemanda", f"+{sobredemanda}%", "Demanda por encima de la capacidad", warning=sobredemanda > 0)
    with c3:
        metric_card("Cupos disponibles", cupos_disponibles, "Suma de cupos libres", warning=cupos_disponibles == 0)
    with c4:
        metric_card("Exceso estimado", exceso, "Vehículos sin cupo aprox.", warning=exceso > 0)

    if ocupacion_general > 100:
        st.markdown(f"""
        <div class='danger-box'>
            <b>Alerta:</b> a las <b>{hora_seleccionada}</b> la demanda supera la capacidad del sistema.
            Este dato justifica medidas como tarifa diferenciada, Mobility Budget y prioridad de acceso.
        </div>
        """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Disponibilidad por parqueadero")
        fig = px.bar(
            resumen,
            x="Parqueadero",
            y="Cupos disponibles",
            color="Estado",
            text="Cupos disponibles",
            title=f"Cupos disponibles a las {hora_seleccionada}"
        )
        fig.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Ocupación por parqueadero")
        fig2 = px.bar(
            resumen,
            x="Parqueadero",
            y="Ocupación (%)",
            color="Estado",
            text="Ocupación (%)",
            title=f"Ocupación a las {hora_seleccionada}"
        )
        fig2.add_hline(y=100, line_dash="dash", annotation_text="Capacidad máxima")
        fig2.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Curva general de ocupación")
    fig3 = px.line(
        ocupacion_horas,
        x="Hora",
        y="Ocupación (%)",
        markers=True,
        text="Ocupación (%)",
        title="Comportamiento general durante el día"
    )
    fig3.add_hline(y=100, line_dash="dash", annotation_text="Capacidad máxima")
    fig3.update_traces(textposition="top center")
    fig3.update_layout(height=430, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig3, use_container_width=True)

elif pagina == "Tarifa F1":
    page_header(
        "F1 — Tarifa diferenciada para motocicletas",
        "Instrumento de desincentivo económico según flexibilidad modal y accesibilidad."
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Motos promedio/día", MOTOS_PROMEDIO_DIA_2026, "Semana analizada 2026")
    with c2:
        metric_card("Tarifa promedio", money(TARIFA_MOTO_PROMEDIO), "Promedio ponderado")
    with c3:
        metric_card("Recaudo mensual", money(RECAUDO_MENSUAL_D1), "438 × 7.000 × 22")
    with c4:
        metric_card("Contratistas", f"{FLEXIBILIDAD_MODAL_CONTRATISTAS}%", "Flexibilidad modal")

    st.markdown("### Tarifa diaria propuesta por segmento")
    st.dataframe(tarifas_segmento_df, use_container_width=True, hide_index=True)

    col1, col2 = st.columns(2)
    with col1:
        tarifas_num = pd.DataFrame({
            "Segmento": ["Docentes/Admin.", "Posgrado", "Pregrado", "Contratistas"],
            "Tarifa diaria": [TARIFA_DOCENTES_ADMIN, TARIFA_POSGRADO, TARIFA_PREGRADO, TARIFA_CONTRATISTAS]
        })
        fig = px.bar(
            tarifas_num,
            x="Segmento",
            y="Tarifa diaria",
            color="Segmento",
            text="Tarifa diaria",
            title="Tarifa según nivel de flexibilidad modal"
        )
        fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(
            escenarios_df,
            x="Escenario",
            y="Recaudo mensual estimado",
            color="Escenario",
            text="Recaudo mensual estimado",
            title="Recaudo mensual por escenario"
        )
        fig2.update_traces(texttemplate="%{text:$,.0f}", textposition="outside")
        fig2.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("""
    <div class='info-box'>
        La tarifa diferenciada cobra más a quienes tienen mejores alternativas sostenibles y mantiene
        condiciones preferenciales para usuarios con menor accesibilidad o necesidad funcional.
    </div>
    """, unsafe_allow_html=True)

elif pagina == "Mobility Budget F2":
    page_header(
        "F2 — Mobility Budget",
        "Incentivo positivo financiado con el recaudo de la tarifa de motocicletas."
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Recaudo mensual D1", money(RECAUDO_MENSUAL_D1), "Tarifa motos")
    with c2:
        metric_card("Costo mensual D2", money(COSTO_MENSUAL_D2), "150 × 100.000")
    with c3:
        metric_card("Beneficiarios", BENEFICIARIOS_INICIALES_MB, "Usuarios iniciales")
    with c4:
        metric_card("Balance", money(BALANCE_D1_D2), "Superávit estimado")

    st.markdown("### Valor mensual propuesto por segmento")
    st.dataframe(mobility_segmento_df, use_container_width=True, hide_index=True)

    usos_df = pd.DataFrame({
        "Uso permitido": [
            "Transporte público SITVA",
            "Recargas tarjeta Cívica",
            "Bicicleta pública",
            "Micromovilidad",
            "Bicicleta compartida",
            "Combinaciones multimodales"
        ],
        "Objetivo": [
            "Reducir costo de transporte público",
            "Facilitar viajes cotidianos en Metro y buses",
            "Apoyar viajes cortos sostenibles",
            "Resolver última milla",
            "Sustituir viajes cortos en moto",
            "Combinar SITVA, caminata y bicicleta"
        ]
    })

    st.markdown("### Usos permitidos del Mobility Budget")
    st.dataframe(usos_df, use_container_width=True, hide_index=True)

    balance_df = pd.DataFrame({
        "Concepto": ["Recaudo mensual D1", "Costo mensual D2", "Balance estimado"],
        "Valor": [RECAUDO_MENSUAL_D1, COSTO_MENSUAL_D2, BALANCE_D1_D2]
    })

    fig = px.bar(
        balance_df,
        x="Concepto",
        y="Valor",
        color="Concepto",
        text="Valor",
        title="Viabilidad financiera del Mobility Budget"
    )
    fig.update_traces(texttemplate="%{text:$,.0f}", textposition="outside")
    fig.update_layout(height=430, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

elif pagina == "Prioridad F3":
    page_header(
        "F3 — Sistema de prioridad de acceso",
        "Matriz integral de prioridad, tarifa e incentivo."
    )

    st.markdown("### Matriz integral de prioridad, tarifa e incentivo")
    st.dataframe(prioridad_df, use_container_width=True, hide_index=True)

    prioridad_graf = pd.DataFrame({
        "Nivel": ["Alta", "Media-alta", "Media", "Baja pregrado", "Baja contratistas"],
        "Tarifa diaria": [0, TARIFA_DOCENTES_ADMIN, TARIFA_POSGRADO, TARIFA_PREGRADO, TARIFA_CONTRATISTAS]
    })

    fig = px.bar(
        prioridad_graf,
        x="Nivel",
        y="Tarifa diaria",
        color="Nivel",
        text="Tarifa diaria",
        title="Relación entre prioridad y tarifa diaria"
    )
    fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
    fig.update_layout(height=430, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class='info-box'>
        La prioridad se define con tres criterios: necesidad funcional, accesibilidad al SITVA y flexibilidad modal.
        Quienes tienen mejores alternativas sostenibles tienen menor prioridad y mayor tarifa.
    </div>
    """, unsafe_allow_html=True)

elif pagina == "Monitoreo integral":
    page_header(
        "Monitoreo integral F1-F2-F3",
        "Seguimiento de la estrategia integral de gestión del parqueadero."
    )

    st.markdown("### Relación entre herramientas")
    st.dataframe(f123_df, use_container_width=True, hide_index=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Cambio conservador", "10%", "Primeros meses")
    with c2:
        metric_card("Cambio optimista", "20% - 30%", "Con mejoras C1 y C2")
    with c3:
        metric_card("Balance D1-D2", money(BALANCE_D1_D2), "Viabilidad financiera")
    with c4:
        metric_card("Usuarios MB", BENEFICIARIOS_INICIALES_MB, "Beneficiarios iniciales")

    col1, col2 = st.columns(2)

    with col1:
        impacto = pd.DataFrame({
            "Escenario": ["Conservador", "Optimista bajo", "Optimista alto"],
            "Cambio modal esperado (%)": [10, 20, 30]
        })
        fig = px.bar(
            impacto,
            x="Escenario",
            y="Cambio modal esperado (%)",
            color="Escenario",
            text="Cambio modal esperado (%)",
            title="Impacto modal esperado"
        )
        fig.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(
            escenarios_df,
            x="Escenario",
            y="Motos/día estimadas",
            color="Escenario",
            text="Motos/día estimadas",
            title="Reducción esperada de motos por día"
        )
        fig2.update_layout(height=420, plot_bgcolor="white", paper_bgcolor="white")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("""
    <div class='info-box'>
        F1 regula el uso de la motocicleta mediante tarifa, F2 transforma parte del recaudo en incentivos
        sostenibles y F3 garantiza que los cupos se asignen a quienes realmente los necesitan.
    </div>
    """, unsafe_allow_html=True)

elif pagina == "Historial":
    page_header("Historial de parqueo", "Ejemplo de registro mensual para mostrar gasto acumulado.")

    gasto_historial = historial["Tarifa"].sum()
    ingresos = len(historial)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Ingresos registrados", ingresos, "Movimientos del mes")
    with c2:
        metric_card("Gasto acumulado", money(gasto_historial), "Según registros")
    with c3:
        metric_card("Carros", len(historial[historial["Vehículo"] == "Carro"]), "Ingresos en carro")
    with c4:
        metric_card("Motos", len(historial[historial["Vehículo"] == "Moto"]), "Ingresos en moto")

    historial_vista = historial.copy()
    historial_vista["Tarifa"] = historial_vista["Tarifa"].apply(money)
    st.dataframe(historial_vista, use_container_width=True, hide_index=True)

elif pagina == "Comparativa SITVA":
    page_header(
        "Comparativa mensual de costos",
        "Comparación entre parqueadero y alternativas de movilidad."
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Carro", money(GASTO_MENSUAL_CARRO), f"{money(TARIFA_CARRO)} × {DIAS_MES} días")
    with c2:
        metric_card("Moto actual", money(GASTO_MENSUAL_MOTO_ACTUAL), f"{money(TARIFA_MOTO_ACTUAL)} × {DIAS_MES} días")
    with c3:
        metric_card("Moto promedio", money(GASTO_MENSUAL_MOTO_PROMEDIO), f"{money(TARIFA_MOTO_PROMEDIO)} × {DIAS_MES} días")
    with c4:
        metric_card("SITVA", money(GASTO_MENSUAL_SITVA), f"{money(TARIFA_SITVA)} × 2 viajes × {DIAS_MES} días")

    comparativa = pd.DataFrame({
        "Modo": ["Carro", "Moto actual", "Moto promedio propuesta", "SITVA"],
        "Costo mensual": [GASTO_MENSUAL_CARRO, GASTO_MENSUAL_MOTO_ACTUAL, GASTO_MENSUAL_MOTO_PROMEDIO, GASTO_MENSUAL_SITVA]
    })

    fig = px.bar(
        comparativa,
        x="Modo",
        y="Costo mensual",
        color="Modo",
        text="Costo mensual",
        title="Costo mensual estimado por modo"
    )
    fig.update_traces(texttemplate="%{text:$,.0f}", textposition="outside")
    fig.update_layout(height=430, plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

elif pagina == "Datos del sistema":
    page_header(
        "Datos del sistema",
        "Bases usadas por el prototipo para ocupación, tarifas, incentivos y prioridad."
    )

    st.markdown("### Capacidad por parqueadero")
    st.dataframe(capacidad_df, use_container_width=True, hide_index=True)

    st.markdown("### Ocupación general horaria")
    st.dataframe(ocupacion_horas, use_container_width=True, hide_index=True)

    st.markdown("### Ocupación por parqueadero")
    st.dataframe(ocupacion_parqueaderos, use_container_width=True, hide_index=True)

    st.markdown("### Tarifa diferenciada F1")
    st.dataframe(tarifas_segmento_df, use_container_width=True, hide_index=True)

    st.markdown("### Escenarios de cambio modal y recaudo")
    escenarios_vista = escenarios_df.copy()
    escenarios_vista["Recaudo mensual estimado"] = escenarios_vista["Recaudo mensual estimado"].apply(money)
    st.dataframe(escenarios_vista, use_container_width=True, hide_index=True)

    st.markdown("### Mobility Budget F2")
    st.dataframe(mobility_segmento_df, use_container_width=True, hide_index=True)

    st.markdown("### Matriz F3")
    st.dataframe(prioridad_df, use_container_width=True, hide_index=True)
