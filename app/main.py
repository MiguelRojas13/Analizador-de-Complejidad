"""
Aplicación principal mejorada de Streamlit para el analizador de complejidades.
"""

import streamlit as st
import os
import sys
import time

# Add parent directory to path to enable absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.analyzer import ComplexityAnalyzer
from app.core.models import AnalysisResult
from app.llm.groq_client import GroqClient
from app.ui.components import (
    render_complexity_badge,
    render_metric_card,
    render_step_by_step,
    render_info_box,
    render_section_header
)
from app.ui.diagrams import DiagramComponent
from app.data.examples import get_all_examples, get_categories
from app.config import config

# Configuración de la página
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state=config.SIDEBAR_STATE
)

# Título principal
st.title("📊 Analizador de Complejidades Algorítmicas")
st.markdown("Analiza la complejidad computacional de algoritmos en pseudocódigo usando IA")

# Inicializar session state
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []
if 'selected_code' not in st.session_state:
    st.session_state.selected_code = ""
if 'analysis_time' not in st.session_state:
    st.session_state.analysis_time = None

# Sidebar - Configuración
with st.sidebar:
    st.header("⚙️ Configuración")

    # API Key - Manejo seguro
    # Si hay key en .env, usarla automáticamente sin mostrarla
    env_api_key = config.GROQ_API_KEY

    if env_api_key:
        # Hay key en .env - usarla directamente
        api_key = env_api_key
        st.success("✅ API Key configurada desde .env")
        st.caption("La key está protegida y no se muestra por seguridad")

        # Opción para usar una key diferente (opcional)
        use_different_key = st.checkbox("🔄 Usar una API key diferente", value=False)

        if use_different_key:
            custom_key = st.text_input(
                "Ingresa otra API Key de Groq",
                type="password",
                help="Esta key temporal reemplazará la del .env para esta sesión"
            )
            if custom_key:
                api_key = custom_key
                st.info("🔑 Usando API key personalizada para esta sesión")
    else:
        # No hay key en .env - solicitar una
        api_key = st.text_input(
            "Groq API Key",
            type="password",
            help="Ingresa tu API key de Groq. Recomendación: agrégala al archivo .env"
        )

        if not api_key:
            st.warning("⚠️ Por favor ingresa tu API key de Groq")
            st.markdown("[🔑 Obtén tu API key aquí](https://console.groq.com)")
            st.info("💡 **Tip**: Agrega tu key al archivo `.env` para no tener que ingresarla cada vez")
            st.stop()

    st.divider()

    # Ejemplos
    st.header("📚 Galería de Ejemplos")

    examples = get_all_examples()
    categories = get_categories()

    # Filtro por categoría
    category_filter = st.selectbox(
        "Filtrar por categoría:",
        ["Todas"] + categories
    )

    # Filtrar ejemplos
    if category_filter == "Todas":
        filtered_examples = examples
    else:
        filtered_examples = {
            name: data for name, data in examples.items()
            if data["category"] == category_filter
        }

    selected_example = st.selectbox(
        "Selecciona un ejemplo:",
        ["Personalizado"] + list(filtered_examples.keys())
    )

    # Mostrar descripción del ejemplo
    if selected_example != "Personalizado":
        example_data = filtered_examples[selected_example]
        st.caption(f"📝 {example_data['description']}")
        st.caption(f"🏷️ Categoría: {example_data['category']}")

    if st.button("📋 Cargar Ejemplo", use_container_width=True):
        if selected_example != "Personalizado":
            st.session_state.selected_code = filtered_examples[selected_example]["code"]
            st.success(f"✅ Ejemplo '{selected_example}' cargado")
            st.rerun()

# Layout principal con tabs
tab1, tab2, tab3 = st.tabs(["📝 Editor", "📊 Resultados", "💬 Chat"])

# Tab 1: Editor
with tab1:
    render_section_header("Editor de Pseudocódigo", "✍️")

    # Editor de código
    default_code = st.session_state.selected_code or """FOR i = 1 TO n DO
    FOR j = 1 TO n DO
        sum = sum + A[i][j]
    END FOR
END FOR"""

    pseudocode = st.text_area(
        "Ingresa tu pseudocódigo:",
        value=default_code,
        height=350,
        help="Escribe tu algoritmo en pseudocódigo usando estructuras como FOR, WHILE, IF, etc."
    )

    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        analyze_button = st.button("🔍 Analizar Complejidad", type="primary", use_container_width=True)
    with col2:
        if st.button("🗑️ Limpiar", use_container_width=True):
            st.session_state.selected_code = ""
            st.rerun()
    with col3:
        lines = len(pseudocode.split('\n'))
        st.metric("Líneas", lines)

    # Análisis
    if analyze_button:
        if not pseudocode.strip():
            st.error("⚠️ Por favor ingresa un pseudocódigo válido")
        else:
            try:
                with st.spinner("🔄 Analizando complejidad..."):
                    # Iniciar cronómetro
                    start_time = time.time()

                    # Inicializar cliente y analizador
                    client = GroqClient(api_key)
                    analyzer = ComplexityAnalyzer(client)

                    # Analizar
                    result = analyzer.analyze(pseudocode)

                    # Calcular tiempo transcurrido
                    end_time = time.time()
                    elapsed_time = end_time - start_time

                    st.session_state.analysis_result = result
                    st.session_state.analysis_time = elapsed_time
                    st.session_state.chat_messages = []  # Limpiar chat

                    st.success(f"✅ Análisis completado exitosamente en {elapsed_time:.2f} segundos")
                    st.balloons()
                    render_info_box(
                        "Análisis Completado",
                        f"Tiempo de análisis: {elapsed_time:.2f}s • Ve a la pestaña 'Resultados' para ver el análisis detallado",
                        "success"
                    )

            except Exception as e:
                st.error(f"❌ Error al analizar: {str(e)}")
                render_info_box(
                    "Error de Análisis",
                    f"Detalles técnicos: {str(e)}",
                    "error"
                )

# Tab 2: Resultados
with tab2:
    if st.session_state.analysis_result is None:
        render_info_box(
            "Sin Análisis",
            "Primero analiza un algoritmo en la pestaña 'Editor' para ver los resultados.",
            "info"
        )
    else:
        result: AnalysisResult = st.session_state.analysis_result

        # Mostrar tiempo de análisis si está disponible
        if st.session_state.analysis_time is not None:
            st.info(f"⏱️ **Tiempo de análisis:** {st.session_state.analysis_time:.2f} segundos")

        # Complejidad
        render_section_header("Complejidad Computacional", "🎯")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            render_metric_card("Peor Caso (Big O)", result.complexity.big_o, "🔴")
        with col2:
            render_metric_card("Mejor Caso (Big Ω)", result.complexity.big_omega, "🟢")
        with col3:
            render_metric_card("Caso Promedio (Big Θ)", result.complexity.big_theta, "🟡")
        with col4:
            if st.session_state.analysis_time is not None:
                st.metric("⏱️ Tiempo", f"{st.session_state.analysis_time:.2f}s")

        if result.complexity.tight_bound:
            st.info(f"📌 **Cota Fuerte:** {result.complexity.tight_bound}")

        # Badge de eficiencia
        render_complexity_badge(result.efficiency_badge)

        st.divider()

        # Tipo y Patrón
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📂 Tipo de Algoritmo")
            st.markdown(f"**{result.algorithm_type.capitalize()}**")

        with col2:
            st.subheader("🏷️ Patrón Detectado")
            pattern_text = result.pattern_detected if result.pattern_detected else "No detectado"
            st.markdown(f"**{pattern_text}**")

        # Relación de recurrencia (solo para algoritmos recursivos)
        if result.recurrence_relation and result.algorithm_type == "recursivo":
            st.divider()
            st.subheader("🔢 Relación de Recurrencia")
            st.code(result.recurrence_relation, language="text")
            st.caption("💡 Esta relación matemática describe cómo el problema se divide en subproblemas más pequeños")

        st.divider()

        # Cálculo Matemático - Explicación de cómo se llega al resultado
        st.subheader("🧮 Cálculo de Complejidad")
        with st.expander("📐 Ver cálculo detallado", expanded=True):
            st.markdown("### ¿Cómo se calcula la complejidad?")

            # Mostrar el pseudocódigo analizado
            st.code(result.pseudocode, language="text")

            # Explicación del cálculo
            if "O(n²)" in result.complexity.big_o or "O(n^2)" in result.complexity.big_o:
                st.markdown("""
                **Análisis:**
                1. **Identificar bucles anidados**: Hay 2 bucles FOR, uno dentro del otro
                2. **Contar iteraciones**:
                   - Bucle externo: ejecuta **n veces**
                   - Bucle interno: ejecuta **n veces** (por cada iteración del externo)
                3. **Multiplicar**: n × n = **n²**
                4. **Resultado**: La complejidad es **O(n²)** (cuadrática)

                **En números reales:**
                - Si n = 10 → 10 × 10 = **100 operaciones**
                - Si n = 100 → 100 × 100 = **10,000 operaciones**
                - Si n = 1000 → 1000 × 1000 = **1,000,000 operaciones** ⚠️
                """)
            elif "O(n)" in result.complexity.big_o and "log" not in result.complexity.big_o.lower():
                st.markdown("""
                **Análisis:**
                1. **Identificar bucles**: Hay 1 bucle simple
                2. **Contar iteraciones**: El bucle ejecuta **n veces**
                3. **Resultado**: La complejidad es **O(n)** (lineal)

                **En números reales:**
                - Si n = 10 → **10 operaciones**
                - Si n = 100 → **100 operaciones**
                - Si n = 1000 → **1,000 operaciones** ✅
                """)
            elif "O(log n)" in result.complexity.big_o or "O(log" in result.complexity.big_o:
                st.markdown("""
                **Análisis:**
                1. **Identificar división**: El problema se divide a la mitad en cada paso
                2. **Contar divisiones**: Se necesitan **log₂(n)** pasos para llegar a 1
                3. **Resultado**: La complejidad es **O(log n)** (logarítmica)

                **En números reales:**
                - Si n = 1000 → log₂(1000) ≈ **10 operaciones** 🚀
                - Si n = 1,000,000 → log₂(1,000,000) ≈ **20 operaciones** ⚡
                """)
            else:
                st.markdown(f"""
                **Complejidad detectada:** {result.complexity.big_o}

                Para más detalles sobre este tipo de complejidad, consulta el análisis paso a paso abajo.
                """)

        st.divider()

        # Análisis paso a paso
        render_step_by_step(result.step_by_step)

        st.divider()

        # Resumen
        st.subheader("📝 Resumen Ejecutivo")
        st.info(result.summary)

        st.divider()

        # Gráfica comparativa
        st.subheader("📈 Comparación Visual de Complejidades")
        st.caption("Este gráfico muestra cómo crece el tiempo de ejecución según el tamaño de entrada (n)")

        diagram_component = DiagramComponent()
        diagram_component.render_complexity_chart(result.complexity.big_o)

        # Explicación del gráfico
        with st.expander("ℹ️ ¿Cómo leer este gráfico?"):
            st.markdown("""
            **Eje X (horizontal)**: Tamaño de entrada (n) - cuántos elementos procesa el algoritmo
            **Eje Y (vertical)**: Tiempo de ejecución relativo - cuánto tarda el algoritmo

            **Las líneas representan:**
            - 🟢 **O(1)** y **O(log n)**: Crecimiento muy lento (óptimo)
            - 🔵 **O(n)** y **O(n log n)**: Crecimiento moderado (eficiente)
            - 🟡 **O(n²)**: Crecimiento rápido (aceptable para n pequeño)
            - 🔴 **O(2ⁿ)**: Crecimiento explosivo (ineficiente)

            **Tu algoritmo** está marcado con un punto en su línea correspondiente.
            """)

        # Tabla comparativa
        with st.expander("📊 Ver tabla de complejidades comunes"):
            diagram_component.render_comparison_table()

        st.divider()

        # Diagrama de flujo
        st.subheader("🔀 Diagrama de Flujo")
        st.caption("Representación visual del flujo de ejecución del algoritmo")

        diagram_component.render_mermaid_diagram(result.diagram_mermaid)

        with st.expander("ℹ️ ¿Cómo leer este diagrama?"):
            st.markdown("""
            **Símbolos:**
            - 🟢 **Círculos**: Inicio y fin del algoritmo
            - 🔵 **Rectángulos**: Operaciones y asignaciones
            - 🟡 **Rombos**: Decisiones (IF, condiciones)
            - ➡️ **Flechas**: Flujo de ejecución

            **Sigue las flechas** para entender el orden de ejecución del algoritmo.
            Los **bucles** se representan con flechas que vuelven hacia atrás.
            """)


# Tab 3: Chat
with tab3:
    if st.session_state.analysis_result is None:
        render_info_box(
            "Chat No Disponible",
            "Primero analiza un algoritmo para poder hacer preguntas sobre él.",
            "info"
        )
    else:
        render_section_header("Chat Interactivo", "💬")

        st.markdown("""
        Haz preguntas sobre el análisis realizado. Por ejemplo:
        - "¿Por qué la complejidad es cuadrática?"
        - "¿Cómo puedo mejorar la eficiencia?"
        - "¿Qué pasa si cambio el bucle interno?"
        """)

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
                with st.spinner("🤔 Pensando..."):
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
col1, col2 = st.columns(2)
with col1:
    st.markdown("📚 [Documentación](https://github.com/MiguelRojas13/Analizador-de-Complejidad)")
with col2:
    st.markdown("⭐ [GitHub](https://github.com/MiguelRojas13)")

st.markdown("""
<div style='text-align: center; color: #666; margin-top: 20px;'>
    <p>Realizado para la materia de Análisis y Diseño de Algoritmos 2025-2</p>
    <p style='margin-top: 5px;'>Desarrollado con ❤️ usando Streamlit y Groq | Versión 1.0.0</p>
</div>
""", unsafe_allow_html=True)
