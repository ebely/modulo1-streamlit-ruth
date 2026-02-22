

import streamlit as st
import pandas as pd
import plotly.express as px


st.sidebar.title("Menú")
opcion = st.sidebar.selectbox(
    "Selecciona una opción",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

# ---------------- HOME ----------------
if opcion == "Home":
    st.title("Proyecto Módulo 1 – Fundamentos")
    st.write("Nombre: Ruth Llalla")
    st.write("Curso: Python Fundamentals")
    st.write("Año: 2026")
    st.write("Descripción: Aplicación en Streamlit que integra conceptos de programación básica, estructuras de datos, funciones, programación funcional y POO.")
    st.write("Tecnologías utilizadas: Python y Streamlit")

# ---------------- EJERCICIO 1 ----------------
import streamlit as st
import pandas as pd

# Simulación de la opción seleccionada


if opcion == "Ejercicio 1":
    # 1. Encabezado con estilo
    st.markdown(f"<h2 style='color: #144aa7;'>📊 Control de Presupuesto</h2>", unsafe_allow_html=True)
    st.info("Administra tus finanzas comparando tus ingresos contra tus gastos reales.")

    # 2. Organización en columnas para la entrada de datos
    col_input1, col_input2 = st.columns(2)
    
    with col_input1:
        presupuesto = st.number_input("Presupuesto Total ($)", min_value=0.0, step=100.0, value=1000.0)
    
    with col_input2:
        gasto = st.number_input("Gasto Real ($)", min_value=0.0, step=100.0, value=800.0)

    # 3. Cálculos previos
    diferencia = presupuesto - gasto
    porcentaje = (gasto / presupuesto) * 100 if presupuesto > 0 else 0

    # 4. Botón de acción con estética limpia
    if st.button("Evaluar Estado Financiero", use_container_width=True):
        st.divider()
        
        # 5. Visualización mediante Métricas
        col_m1, col_m2, col_m3 = st.columns(3)
        
        with col_m1:
            st.metric("Presupuesto", f"${presupuesto:,.2f}")
        with col_m2:
            # Color dinámico para la diferencia
            color_delta = "normal" if diferencia >= 0 else "inverse"
            st.metric("Diferencia", f"${diferencia:,.2f}", delta=f"{diferencia:,.2f}", delta_color=color_delta)
        with col_m3:
            st.metric("Uso", f"{porcentaje:.1f}%")

        # 6. Alertas visuales y Gráfico rápido
        if gasto <= presupuesto:
            st.success(f"✅ **¡Buen trabajo!** Estás utilizando el {porcentaje:.1f}% de tus recursos.")
            color_barra = "#8ccd3a" # Verde
        else:
            st.error(f"⚠️ **Atención:** Has excedido tu presupuesto por ${abs(diferencia):,.2f}.")
            color_barra = "#ffb500" # Ámbar/Amarillo


# ---------------- EJERCICIO 2 ----------------
if opcion == "Ejercicio 2":
    # --- CABECERA ESTILIZADA ---
    st.markdown(f"<h2 style='color: #8ccd3a;'>📂 Gestión de Actividades</h2>", unsafe_allow_html=True)
    st.markdown("""
        <div style='background-color: #144aa722; padding: 15px; border-left: 5px solid #144aa7; border-radius: 5px;'>
            Registra y monitorea el estado financiero de tus proyectos en tiempo real.
        </div>
    """, unsafe_allow_html=True)
    st.write("")

    # Inicializar estado
    if "actividades" not in st.session_state:
        st.session_state.actividades = []

    # --- FORMULARIO CON COLUMNAS ---
    with st.expander("➕ Registrar Nueva Actividad", expanded=True):
        with st.form("form_actividad", clear_on_submit=True):
            col1, col2 = st.columns(2)
            with col1:
                nombre = st.text_input("📝 Nombre de la actividad", placeholder="Ej: Campaña Marketing")
                tipo = st.selectbox("🏷️ Tipo", ["Inversión", "Gasto Operativo", "Ahorro"])
            
            with col2:
                presupuesto = st.number_input("💰 Presupuesto asignado", min_value=0.0, step=50.0)
                gasto_real = st.number_input("💸 Gasto real efectuado", min_value=0.0, step=50.0)

            submitted = st.form_submit_button("Guardar Actividad", use_container_width=True)

            if submitted:
                if nombre.strip():
                    nueva_act = {
                        "Actividad": nombre,
                        "Categoría": tipo,
                        "Presupuesto ($)": presupuesto,
                        "Gasto Real ($)": gasto_real,
                        "Balance ($)": presupuesto - gasto_real
                    }
                    st.session_state.actividades.append(nueva_act)
                    st.toast("Actividad guardada con éxito", icon="✅")
                else:
                    st.error("El nombre de la actividad es obligatorio.")

    # --- VISUALIZACIÓN DE DATOS ---
    if st.session_state.actividades:
        df = pd.DataFrame(st.session_state.actividades)
        
        st.divider()
        st.markdown("### 📊 Resumen de Cartera")
        
        # Tabla interactiva con resaltado de colores
        st.dataframe(
            df, 
            use_container_width=True,
            column_config={
                "Balance ($)": st.column_config.NumberColumn(format="$%.2f"),
                "Presupuesto ($)": st.column_config.NumberColumn(format="$%.2f"),
                "Gasto Real ($)": st.column_config.NumberColumn(format="$%.2f"),
            }
        )

        # --- MONITOR DE ESTADO (CARTAS VISUALES) ---
        st.markdown("### 📈 Monitor de Cumplimiento")
        
        # Usamos columnas dinámicas para mostrar el estado de forma compacta
        for i in range(0, len(st.session_state.actividades), 2):
            cols = st.columns(2)
            for j in range(2):
                if i + j < len(st.session_state.actividades):
                    act = st.session_state.actividades[i+j]
                    excedido = act["Gasto Real ($)"] > act["Presupuesto ($)"]
                    
                    # Color y borde dinámico basado en tus colores
                    borde_color = "#ffb500" if excedido else "#8ccd3a"
                    icono = "⚠️" if excedido else "✅"
                    
                    with cols[j]:
                        with st.container(border=True):
                            st.markdown(f"<h4 style='margin:0; color:{borde_color};'>{icono} {act['Actividad']}</h4>", unsafe_allow_html=True)
                            st.caption(f"Categoría: {act['Categoría']}")
                            
                            # Barra de progreso visual
                            progreso = min(act["Gasto Real ($)"] / act["Presupuesto ($)"], 1.0) if act["Presupuesto ($)"] > 0 else 0
                            st.progress(progreso)
                            
                            if excedido:
                                st.write(f"Exceso: :red[$-{abs(act['Balance ($)']):,.2f}]")
                            else:
                                st.write(f"Ahorro: :green[${act['Balance ($)']:,.2f}]")
    else:
        st.info("Aún no hay actividades registradas. Utiliza el formulario superior para comenzar.")

# ---------------- EJERCICIO 3 ----------------
if opcion == "Ejercicio 3":
    # --- CABECERA CON ESTILO ---
    st.markdown(f"<h2 style='color: #ffb500;'>🧪 Funciones y Proyecciones</h2>", unsafe_allow_html=True)
    
    with st.expander("💡 Programación Funcional aquí"):
        st.write("""
        En esta sección calculares el retorno esperado de cada actividad.
        """)
        

    # --- VALIDACIÓN DE DATOS ---
    if "actividades" not in st.session_state or not st.session_state.actividades:
        st.warning("⚠️ No hay datos. Por favor, registra actividades en el **Ejercicio 2** primero.")
        if st.button("Ir al Ejercicio 2"):
            st.session_state.opcion = "Ejercicio 2" # Requiere manejo de navegación
    else:
        # --- PANEL DE CONTROL (SIDEBAR O COLUMNAS) ---
        st.markdown("### ⚙️ Parámetros de Simulación")
        c1, c2 = st.columns([2, 1])
        
        with c1:
            tasa = st.select_slider(
                "Tasa de Retorno Estimada (Mensual)",
                options=[0.01, 0.02, 0.05, 0.10, 0.15, 0.20],
                format_func=lambda x: f"{x*100:.0f}%"
            )
        with c2:
            meses = st.number_input("Plazo (Meses)", min_value=1, max_value=60, value=12)

        # --- LÓGICA FUNCIONAL ---
        # Definimos la lógica de negocio (Pura y reutilizable)
        def calcular_retorno(presupuesto, tasa, meses):
            # Usamos la fórmula de interés simple para este ejemplo
            return presupuesto * (1 + (tasa * meses))

        if st.button("🚀 Ejecutar Proyección Funcional", use_container_width=True):
            # Aplicamos MAP y LAMBDA (El corazón del ejercicio)
            # Nota: Adaptamos las llaves a como las guardamos en el Ejercicio 2
            proyecciones = list(
                map(
                    lambda act: {
                        "Actividad": act["Actividad"],
                        "Inversión Inicial": act["Presupuesto ($)"],
                        "Retorno Final Est.": calcular_retorno(act["Presupuesto ($)"], tasa, meses),
                        "Ganancia Neta": calcular_retorno(act["Presupuesto ($)"], tasa, meses) - act["Presupuesto ($)"]
                    },
                    st.session_state.actividades
                )
            )

            # --- RESULTADOS VISUALES ---
            df_retornos = pd.DataFrame(proyecciones)
            
            st.divider()
            st.markdown(f"### 📈 Resultados a {meses} meses")
            
            # Métricas resumen
            total_ganancia = df_retornos["Ganancia Neta"].sum()
            st.metric("Ganancia Total Proyectada", f"${total_ganancia:,.2f}", delta=f"{tasa*100:.0f}% tasa")


# ---------------- EJERCICIO 4 ----------------
if opcion == "Ejercicio 4":
    # --- ENCABEZADO PERSONALIZADO ---
    st.markdown(f"<h2 style='color: #144aa7;'>🏗️ Programación Orientada a Objetos</h2>", unsafe_allow_html=True)
    
    st.info("""
        Bien, en esta sección se muestra información a mayor detalle de cada objeto
    """)

    # -------- DEFINICIÓN DE LA CLASE MEJORADA --------
    class Actividad:
        def __init__(self, nombre, tipo, presupuesto, gasto_real):
            self.nombre = nombre
            self.tipo = tipo
            self.presupuesto = presupuesto
            self.gasto_real = gasto_real
            # Atributo calculado (Encapsulamiento)
            self.diferencia = self.presupuesto - self.gasto_real
            self.cumple = self.gasto_real <= self.presupuesto

        def render_card(self):
            """Método para dibujar la tarjeta de la actividad en Streamlit"""
            # Definir color basado en el estado (usando tu paleta)
            color_borde = "#8ccd3a" if self.cumple else "#ffb500"
            icono = "✅" if self.cumple else "⚠️"
            estado_txt = "DENTRO DE PRESUPUESTO" if self.cumple else "PRESUPUESTO EXCEDIDO"
            
            # HTML para una tarjeta visualmente atractiva
            st.markdown(f"""
                <div style="
                    border-left: 10px solid {color_borde};
                    background-color: #1e1e1e;
                    padding: 20px;
                    border-radius: 10px;
                    margin-bottom: 15px;
                    box-shadow: 2px 2px 10px rgba(0,0,0,0.3);
                ">
                    <h3 style="margin:0; color: #f0f2f6;">{self.nombre} <span style="font-size: 0.8em; color: {color_borde};">[{self.tipo}]</span></h3>
                    <p style="margin: 5px 0; color: #a3a8b4;">Estado: <b>{estado_txt} {icono}</b></p>
                </div>
            """, unsafe_allow_html=True)

            # Columnas para métricas detalladas
            col1, col2, col3 = st.columns(3)
            col1.metric("Asignado", f"${self.presupuesto:,.2f}")
            col2.metric("Ejecutado", f"${self.gasto_real:,.2f}")
            col3.metric("Balance", f"${self.diferencia:,.2f}", 
                      delta=f"{self.diferencia:,.2f}", 
                      delta_color="normal" if self.cumple else "inverse")
            st.divider()

    # -------- LOGICA DE RENDERIZADO --------
    # Nota: Ajustamos las llaves al formato del Ejercicio 2 (Actividad, Categoría, etc.)
    if "actividades" not in st.session_state or not st.session_state.actividades:
        st.warning("⚠️ No hay datos registrados. Por favor, ve al Ejercicio 2.")
    else:
        st.markdown(f"### 📋 {len(st.session_state.actividades)} Actividades procesadas como Objetos")
        
        # Iteración limpia gracias a la clase
        for act_data in st.session_state.actividades:
            # Instanciación
            obj = Actividad(
                nombre=act_data["Actividad"],
                tipo=act_data["Categoría"],
                presupuesto=act_data["Presupuesto ($)"],
                gasto_real=act_data["Gasto Real ($)"]
            )
            
            # El objeto se encarga de su propia visualización
            obj.render_card()