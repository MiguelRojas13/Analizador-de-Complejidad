"""
Módulo para renderizado de diagramas y gráficas.
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np


class DiagramComponent:
    """Componente para diagramas de flujo y gráficas."""

    @staticmethod
    def render_mermaid_diagram(mermaid_code: str) -> None:
        """
        Renderiza diagrama de flujo Mermaid.
        
        Args:
            mermaid_code: Código Mermaid del diagrama
        """
        st.subheader("🔄 Diagrama de Flujo")
        
        # Limpiar código si viene con backticks
        cleaned_code = mermaid_code.strip()
        if cleaned_code.startswith('```'):
            lines = cleaned_code.split('\n')
            if lines[0].startswith('```'):
                lines = lines[1:]
            if lines and lines[-1].strip() == '```':
                lines = lines[:-1]
            cleaned_code = '\n'.join(lines)
        
        # Renderizar usando st.code con formato mermaid
        st.code(cleaned_code, language="mermaid")
        
        # Nota informativa
        st.info("💡 El diagrama se muestra en sintaxis Mermaid. Para visualizarlo, copia el código en un visualizador Mermaid online.")

    @staticmethod
    def render_complexity_chart(complexity_big_o: str) -> None:
        """
        Renderiza gráfica comparativa de complejidades.
        
        Args:
            complexity_big_o: Notación Big O del algoritmo
        """
        st.subheader("📈 Gráfica Comparativa de Complejidades")
        
        # Datos para la gráfica
        n = np.linspace(1, 100, 100)
        
        complexities = {
            "O(1)": np.ones_like(n),
            "O(log n)": np.log2(n + 1),
            "O(n)": n,
            "O(n log n)": n * np.log2(n + 1),
            "O(n²)": n ** 2,
            "O(n³)": n ** 3 / 100,  # Escalado para visualización
            "O(2ⁿ)": np.minimum(2 ** (n / 10), 10000)
        }
        
        fig = go.Figure()
        
        for name, values in complexities.items():
            # Determinar si es la complejidad actual
            is_current = name.replace(" ", "") in complexity_big_o.replace(" ", "")
            
            fig.add_trace(go.Scatter(
                x=n,
                y=values,
                name=name,
                mode='lines',
                line=dict(
                    width=4 if is_current else 2,
                    dash='solid' if is_current else 'dot'
                ),
                opacity=1.0 if is_current else 0.4,
                hovertemplate=f'<b>{name}</b><br>n=%{{x}}<br>ops=%{{y:.2f}}<extra></extra>'
            ))
        
        fig.update_layout(
            xaxis_title="Tamaño de entrada (n)",
            yaxis_title="Número de operaciones",
            yaxis_type="log",
            template="plotly_white",
            height=500,
            hovermode='x unified',
            legend=dict(
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01,
                bgcolor="rgba(255,255,255,0.8)"
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Leyenda explicativa
        with st.expander("📖 ¿Cómo interpretar esta gráfica?"):
            st.markdown("""
            - **Línea gruesa**: Complejidad de tu algoritmo
            - **Líneas punteadas**: Otras complejidades para comparar
            - **Eje Y (logarítmico)**: Muestra el crecimiento relativo
            
            **Interpretación**:
            - Más plana = más eficiente
            - Más empinada = crece más rápido con el tamaño de entrada
            """)

    @staticmethod
    def render_comparison_table() -> None:
        """Renderiza tabla comparativa de complejidades comunes."""
        st.subheader("📊 Tabla de Complejidades Comunes")
        
        data = {
            "Complejidad": ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)", "O(2ⁿ)", "O(n!)"],
            "Nombre": ["Constante", "Logarítmica", "Lineal", "Linearítmica", "Cuadrática", "Exponencial", "Factorial"],
            "n=10": ["1", "~3", "10", "~33", "100", "1,024", "3,628,800"],
            "n=100": ["1", "~7", "100", "~664", "10,000", "~1.3×10³⁰", "~9.3×10¹⁵⁷"],
            "Ejemplos": [
                "Acceso a array",
                "Búsqueda binaria",
                "Búsqueda lineal",
                "Merge sort",
                "Bubble sort",
                "Subconjuntos",
                "Permutaciones"
            ]
        }
        
        st.table(data)
