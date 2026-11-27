import os
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Consultar Estado de Pedido - Lead 360 | WOW",
    page_icon="🔍",
    layout="wide",
)

estilos = [
    "<style>",
    ".stApp { background: linear-gradient(135deg, #F5C4AF 0%, #E6DDF5 50%, #C7B8E7 100%); background-attachment: fixed; }",
    "header[data-testid='stHeader'] { background-color: rgba(0, 0, 0, 0); }",
    ".block-container { background-color: rgba(255, 255, 255, 0.92); backdrop-filter: blur(12px); border-radius: 22px; padding: 2.2rem 2.8rem; margin-top: 1.8rem; margin-bottom: 2rem; box-shadow: 0 12px 36px rgba(74, 37, 116, 0.14); border: 1px solid rgba(245, 196, 175, 0.7); }",
    "div[data-testid='stForm'] { background-color: #FFFFFF; border-radius: 18px; padding: 2rem; border: 1.5px solid #C7B8E7; box-shadow: 0 6px 22px rgba(74, 37, 116, 0.08); }",
    "div.stButton > button[kind='primary'] { background: linear-gradient(135deg, #4A2574 0%, #7B3FA0 100%); color: #FFFFFF; border: 1.5px solid #F5C4AF; border-radius: 12px; font-weight: 700; padding: 0.6rem 1.2rem; box-shadow: 0 4px 15px rgba(74, 37, 116, 0.28); transition: all 0.2s ease; }",
    "div.stButton > button[kind='primary']:hover { transform: translateY(-2px); box-shadow: 0 6px 22px rgba(74, 37, 116, 0.42); }",
    ".header-title { text-align: center; color: #4A2574; font-weight: 900; font-size: 2rem; margin: 0; }",
    ".header-subtitle { text-align: center; color: #7B3FA0; font-weight: 600; font-size: 1rem; margin-top: 0.25rem; }",
    ".pedido-banner { background: linear-gradient(135deg, #4A2574 0%, #7B3FA0 100%); color: #FFFFFF; padding: 1.35rem 1.75rem; border-radius: 16px; border: 2px solid #F5C4AF; box-shadow: 0 8px 25px rgba(74, 37, 116, 0.28); margin-bottom: 1.3rem; }",
    ".pedido-banner-verde { background: linear-gradient(135deg, #156333 0%, #229954 100%); color: #FFFFFF; padding: 1.35rem 1.75rem; border-radius: 16px; border: 2px solid #A9DFBF; box-shadow: 0 8px 25px rgba(21, 99, 51, 0.28); margin-bottom: 1.3rem; }",
    ".pedido-card { background: #FFFFFF; border-radius: 14px; padding: 1rem 1.25rem; border-left: 6px solid #7B3FA0; border-top: 1px solid #E5DCF2; border-right: 1px solid #E5DCF2; border-bottom: 1px solid #E5DCF2; box-shadow: 0 4px 14px rgba(74, 37, 116, 0.06); margin-bottom: 0.9rem; }",
    ".pedido-card-verde { background: #EAFAF1; border-radius: 14px; padding: 1rem 1.25rem; border-left: 6px solid #1E8449; border-top: 1px solid #ABEBC6; border-right: 1px solid #ABEBC6; border-bottom: 1px solid #ABEBC6; box-shadow: 0 4px 14px rgba(30, 132, 73, 0.12); margin-bottom: 0.9rem; }",
    ".pedido-label { font-size: 0.8rem; font-weight: 800; color: #7B3FA0; text-transform: uppercase; letter-spacing: 0.6px; margin-bottom: 0.25rem; }",
    ".pedido-label-verde { font-size: 0.8rem; font-weight: 800; color: #196F3D; text-transform: uppercase; letter-spacing: 0.6px; margin-bottom: 0.25rem; }",
    ".pedido-value { font-size: 1.08rem; font-weight: 700; color: #4A2574; word-wrap: break-word; min-height: 1.5rem; }",
    ".pedido-value-verde { font-size: 1.15rem; font-weight: 800; color: #145A32; word-wrap: break-word; min-height: 1.5rem; }",
    "</style>",
]
st.markdown("".join(estilos), unsafe_allow_html=True)


def tarjeta_html(etiqueta, valor, es_verde=False):
    clase_card = "pedido-card-verde" if es_verde else "pedido-card"
    clase_label = "pedido-label-verde" if es_verde else "pedido-label"
    clase_valor = "pedido-value-verde" if es_verde else "pedido-value"
    contenido = valor if valor != "" else "&nbsp;"
    return (
        f'<div class="{clase_card}">'
        f'<div class="{clase_label}">{etiqueta}</div>'
        f'<div class="{clase_valor}">{contenido}</div>'
        f'</div>'
    )


@st.cache_data(ttl=10)
def cargar_ventas_nogales():
    carpeta_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_csv = os.path.join(carpeta_actual, "report_ventas_nogales.csv")
    if not os.path.exists(ruta_csv):
        return pd.DataFrame()
    try:
        df = pd.read_csv(ruta_csv, sep=None, engine="python", dtype=str, encoding="utf-8-sig")
    except Exception:
        df = pd.read_csv(ruta_csv, sep=None, engine="python", dtype=str, encoding="latin-1")
    df.columns = df.columns.str.strip()
    return df.fillna("Sin registro")


def mostrar_cabecera():
    carpeta_actual = os.path.dirname(os.path.abspath(__file__))
    col_logo1, col_titulo, col_logo2 = st.columns([1.3, 3.4, 1.3], vertical_alignment="center")

    ruta_wow = os.path.join(carpeta_actual, "logo_wow.png")
    if os.path.exists(ruta_wow):
        col_logo1.image(ruta_wow, use_container_width=True)

    col_titulo.markdown(
        '<h1 class="header-title">Portal de Seguimiento de Pedidos</h1>'
        '<p class="header-subtitle">100% Fibra Optica | Lead 360</p>',
        unsafe_allow_html=True,
    )

    ruta_lead = os.path.join(carpeta_actual, "logo_lead360.png")
    if os.path.exists(ruta_lead):
        col_logo2.image(ruta_lead, use_container_width=True)

    st.markdown("<hr style='border: 1px solid #F5C4AF; margin: 1rem 0 1.5rem 0;'>", unsafe_allow_html=True)


if "vista" not in st.session_state:
    st.session_state["vista"] = "buscador"

if "codigo_consultado" not in st.session_state:
    st.session_state["codigo_consultado"] = ""

mostrar_cabecera()

# ==========================================
# APARTADO 1: BUSCADOR
# ==========================================
if st.session_state["vista"] == "buscador":
    _, col_centro, _ = st.columns([1, 2.6, 1])

    with col_centro.form("form_consulta_pedido"):
        codigo_input = st.text_input(
            "Consultar estado de pedido",
            placeholder="Ingresa el codigo de cliente (cod_cliente)...",
        )
        st.write("")
        btn_buscar = st.form_submit_button(
            "Consultar estado de pedido",
            use_container_width=True,
            type="primary",
        )

    if btn_buscar:
        codigo_limpio = codigo_input.strip()
        if not codigo_limpio:
            st.warning("Por favor, ingresa un codigo de cliente antes de consultar.")
        else:
            st.session_state["codigo_consultado"] = codigo_limpio
            st.session_state["vista"] = "resultado"
            st.rerun()

# ==========================================
# APARTADO 2: RESULTADOS DEL PEDIDO
# ==========================================
elif st.session_state["vista"] == "resultado":
    col_sub, col_volver = st.columns([4.5, 1.5], vertical_alignment="center")
    col_sub.markdown(
        '<h3 style="color: #4A2574; margin: 0;">Detalle del Pedido Consultado</h3>',
        unsafe_allow_html=True,
    )
    if col_volver.button("Nueva consulta", use_container_width=True, type="primary"):
        st.session_state["vista"] = "buscador"
        st.session_state["codigo_consultado"] = ""
        st.rerun()

    st.write("")

    codigo_limpio = st.session_state["codigo_consultado"]
    df_nogales = cargar_ventas_nogales()

    if df_nogales.empty:
        st.error("No se encontro el archivo 'report_ventas_nogales.csv' en el repositorio.")
    elif "cod_cliente" not in df_nogales.columns:
        st.error("La columna 'cod_cliente' no existe en el archivo CSV.")
    else:
        coincidencia = df_nogales[df_nogales["cod_cliente"].str.strip() == codigo_limpio]

        if coincidencia.empty:
            st.error(f"No se encontraron registros para el codigo de cliente: {codigo_limpio}")
        else:
            fila = next(iter(coincidencia.to_dict(orient="records")))

            def obtener(col):
                val = str(fila.get(col, "Sin registro")).strip()
                return val if val and val.lower() != "nan" else "Sin registro"

            estado = obtener("estado_cliente")
            es_instalado = estado.strip().lower() == "instalado"

            f_venta = obtener("fecha_precliente")
            f_inst = obtener("fecha_activacion")
            tipif = "" if es_instalado else obtener("tipificacion_reportada")
            subtipif = "" if es_instalado else obtener("subtipificacion_reportada")
            obs = "" if es_instalado else obtener("observacion")
            depto = obtener("departamento")
            prov = obtener("provincia")
            dist = obtener("distrito")

            clase_banner = "pedido-banner-verde" if es_instalado else "pedido-banner"
            color_sub = "#D4EFDF" if es_instalado else "#F5C4AF"

            banner = [
                f'<div class="{clase_banner}">',
                f'<div style="font-size: 0.85rem; color: {color_sub}; font-weight: 800; text-transform: uppercase;">Codigo de Cliente: {codigo_limpio}</div>',
                f'<div style="font-size: 1.7rem; font-weight: 900; margin-top: 0.25rem;">Estado de pedido: {estado}</div>',
                '</div>',
            ]
            st.markdown("".join(banner), unsafe_allow_html=True)

            c1, c2 = st.columns(2)
            c1.markdown(
                tarjeta_html("1. Estado de pedido", estado, es_verde=es_instalado)
                + tarjeta_html("2. Fecha y hora de venta", f_venta)
                + tarjeta_html("3. Fecha y hora de instalacion", f_inst)
                + tarjeta_html("4. Tipificacion tecnica", tipif),
                unsafe_allow_html=True,
            )
            c2.markdown(
                tarjeta_html("5. Sub tipificacion tecnica", subtipif)
                + tarjeta_html("7. Departamento", depto)
                + tarjeta_html("8. Provincia", prov)
                + tarjeta_html("9. Distrito", dist),
                unsafe_allow_html=True,
            )
            st.markdown(tarjeta_html("6. Comentarios tecnicos", obs), unsafe_allow_html=True)
