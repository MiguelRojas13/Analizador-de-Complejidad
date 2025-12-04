"""
Aplicación principal de Streamlit para el analizador de complejidades.
"""

import streamlit as st
import os
from dotenv import load_dotenv
import plotly.graph_objects as go
import numpy as np

from core.analyzer import ComplexityAnalyzer
from core.models import AnalysisResult
from llm.groq_client import GroqClient

# Cargar variables de entorno
load_dotenv()

# Configuración de la página
st.set_page_config(
    page_title="Analizador de Complejidades",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("📊 Analizador de Complejidades Algorítmicas")
st.markdown("Analiza la complejidad computacional de algoritmos en pseudocódigo usando IA")

# Inicializar session state
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []

# Sidebar - Configuración
with st.sidebar:
    st.header("⚙️ Configuración")
    
    # API Key
    api_key = st.text_input(
        "Groq API Key",
        type="password",
        value=os.getenv("GROQ_API_KEY", ""),
        help="Ingresa tu API key de Groq"
    )
    
    if not api_key:
        st.warning("⚠️ Por favor ingresa tu API key de Groq")
        st.stop()
    
    st.divider()
    
    # Ejemplos
    st.header("📚 Ejemplos")
    
    examples = {
        "Bubble Sort": """FOR i = 1 TO n-1 DO
    FOR j = 1 TO n-i DO
        IF A[j] > A[j+1] THEN
            swap(A[j], A[j+1])
        END IF
    END FOR
END FOR""",
        
        "Búsqueda Binaria": """FUNCTION binary_search(A, n, x)
    low = 1
    high = n
    WHILE low <= high DO
        mid = (low + high) / 2
        IF A[mid] = x THEN
            RETURN mid
        ELSE IF A[mid] < x THEN
            low = mid + 1
        ELSE
            high = mid - 1
        END IF
    END WHILE
    RETURN -1
END FUNCTION""",
        
        "Fibonacci Recursivo": """FUNCTION fibonacci(n)
    IF n <= 1 THEN
        RETURN n
    ELSE
        RETURN fibonacci(n-1) + fibonacci(n-2)
    END IF
END FUNCTION"""
    }
    
    selected_example = st.selectbox("Selecciona un ejemplo:", ["Personalizado"] + list(examples.keys()))
    
    if st.button("📋 Cargar Ejemplo"):
        if selected_example != "Personalizado":
            st.session_state.example_code = examples[selected_example]
            st.success(f"Ejemplo '{selected_example}' cargado")

# Layout principal con tabs
tab1, tab2, tab3 = st.tabs(["📝 Editor", "📊 Resultados", "💬 Chat"])

# Tab 1: Editor
with tab1:
    st.header("Editor de Pseudocódigo")
    
    # Editor de código
    default_code = st.session_state.get('example_code', """FOR i = 1 TO n DO
    FOR j = 1 TO n DO
        sum = sum + A[i][j]
    END FOR
END FOR""")
    
    pseudocode = st.text_area(
        "Ingresa tu pseudocódigo:",
        value=default_code,
        height=300,
        help="Escribe tu algoritmo en pseudocódigo"
    )
    
    col1, col2 = st.columns([1, 4])
    with col1:
        analyze_button = st.button("🔍 Analizar", type="primary", use_container_width=True)
    with col2:
        if st.button("🗑️ Limpiar", use_container_width=True):
            st.session_state.example_code = ""
            st.rerun()
    
    # Análisis
    if analyze_button:
        if not pseudocode.strip():
            st.error("⚠️ Por favor ingresa un pseudocódigo válido")
        else:
            try:
                with st.spinner("Analizando complejidad..."):
                    # Inicializar cliente y analizador
                    client = GroqClient(api_key)
                    analyzer = ComplexityAnalyzer(client)
                    
                    # Analizar
                    result = analyzer.analyze(pseudocode)
                    st.session_state.analysis_result = result
                    st.session_state.chat_messages = []  # Limpiar chat
                    
                    st.success("✅ Análisis completado")
                    st.info("👉 Ve a la pestaña 'Resultados' para ver el análisis completo")
                    
            except Exception as e:
                st.error(f"❌ Error al analizar: {str(e)}")

# Tab 2: Resultados
with tab2:
    if st.session_state.analysis_result is None:
        st.info("👈 Primero analiza un algoritmo en la pestaña 'Editor'")
    else:
        result: AnalysisResult = st.session_state.analysis_result
        
        # Complejidad
        st.header("🎯 Complejidad Computacional")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🔴 Peor Caso (Big O)", result.complexity.big_o)
        with col2:
            st.metric("🟢 Mejor Caso (Big Ω)", result.complexity.big_omega)
        with col3:
            st.metric("🟡 Caso Promedio (Big Θ)", result.complexity.big_theta)
        
        if result.complexity.tight_bound:
            st.info(f"📌 **Cota Fuerte:** {result.complexity.tight_bound}")
        
        # Badge de eficiencia
        badge_colors = {
            "optimal": "🟢",
            "efficient": "🟡",
            "acceptable": "🟠",
            "inefficient": "🔴"
        }
        badge_texts = {
            "optimal": "ÓPTIMO",
            "efficient": "EFICIENTE",
            "acceptable": "ACEPTABLE",
            "inefficient": "INEFICIENTE"
        }
        
        badge_color = badge_colors.get(result.efficiency_badge.value, "⚪")
        badge_text = badge_texts.get(result.efficiency_badge.value, "DESCONOCIDO")
        st.markdown(f"### {badge_color} Eficiencia: **{badge_text}**")
        
        st.divider()
        
        # Tipo y Patrón
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📂 Tipo de Algoritmo")
            st.write(f"**{result.algorithm_type.value.capitalize()}**")
        
        with col2:
            st.subheader("🏷️ Patrón Detectado")
            pattern_text = result.pattern_detected.value if result.pattern_detected else "No detectado"
            st.write(f"**{pattern_text}**")
        
        # Relación de recurrencia
        if result.recurrence_relation:
            st.subheader("🔢 Relación de Recurrencia")
            st.code(result.recurrence_relation, language="text")
        
        st.divider()
        
        # Análisis paso a paso
        st.subheader("📋 Análisis Paso a Paso")
        for i, step in enumerate(result.step_by_step, 1):
            st.markdown(f"**{i}.** {step}")
        
        st.divider()
        
        # Resumen
        st.subheader("📝 Resumen")
        st.info(result.summary)
        
        st.divider()
        
        # Gráfica comparativa
        st.subheader("📈 Gráfica Comparativa de Complejidades")
        
        n = np.linspace(1, 100, 100)
        complexities = {
            "O(1)": np.ones_like(n),
            "O(log n)": np.log2(n + 1),
            "O(n)": n,
            "O(n log n)": n * np.log2(n + 1),
            "O(n²)": n ** 2,
            "O(2ⁿ)": np.minimum(2 ** (n / 10), 10000)
        }
        
        fig = go.Figure()
        
        for name, values in complexities.items():
            is_current = name in result.complexity.big_o
            fig.add_trace(go.Scatter(
                x=n, y=values, name=name,
                mode='lines',
                line=dict(
                    width=4 if is_current else 2,
                    dash='solid' if is_current else 'dot'
                ),
                opacity=1.0 if is_current else 0.5
            ))
        
        fig.update_layout(
            xaxis_title="Tamaño de entrada (n)",
            yaxis_title="Número de operaciones",
            yaxis_type="log",
            template="plotly_white",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # Diagrama de flujo
        st.subheader("🔄 Diagrama de Flujo")
        try:
            st.code(result.diagram_mermaid, language="mermaid")
        except Exception:
            st.text(result.diagram_mermaid)

# Tab 3: Chat
with tab3:
    if st.session_state.analysis_result is None:
        st.info("👈 Primero analiza un algoritmo para poder hacer preguntas")
    else:
        st.header("💬 Chat sobre el Análisis")
        
        # Mostrar mensajes del chat
        for msg in st.session_state.chat_messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
        
        # Input del chat
        if prompt := st.chat_input("Pregunta sobre el análisis..."):
            # Agregar mensaje del usuario
            st.session_state.chat_messages.append({
                "role": "user",
                "content": prompt
            })
            
            with st.chat_message("user"):
                st.write(prompt)
            
            # Obtener respuesta
            with st.chat_message("assistant"):
                with st.spinner("Pensando..."):
                    try:
                        client = GroqClient(api_key)
                        analyzer = ComplexityAnalyzer(client)
                        response = analyzer.chat(
                            question=prompt,
                            context=st.session_state.analysis_result
                        )
                        st.write(response)
                        
                        # Guardar respuesta
                        st.session_state.chat_messages.append({
                            "role": "assistant",
                            "content": response
                        })
                    except Exception as e:
                        st.error(f"Error: {str(e)}")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Desarrollado con ❤️ usando Streamlit y Groq</p>
</div>
""", unsafe_allow_html=True)
