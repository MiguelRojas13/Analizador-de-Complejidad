"""
Componentes reutilizables para la UI.
"""

import streamlit as st
from typing import Optional


def render_complexity_badge(efficiency: str) -> None:
    """
    Renderiza un badge de eficiencia.
    
    Args:
        efficiency: Nivel de eficiencia (optimal, efficient, acceptable, inefficient)
    """
    badge_config = {
        "optimal": {"emoji": "🟢", "text": "ÓPTIMO", "color": "#28a745"},
        "efficient": {"emoji": "🟡", "text": "EFICIENTE", "color": "#ffc107"},
        "acceptable": {"emoji": "🟠", "text": "ACEPTABLE", "color": "#fd7e14"},
        "inefficient": {"emoji": "🔴", "text": "INEFICIENTE", "color": "#dc3545"}
    }
    
    config = badge_config.get(efficiency, badge_config["acceptable"])
    
    st.markdown(f"""
    <div style='
        background-color: {config['color']}22;
        border: 2px solid {config['color']};
        border-radius: 10px;
        padding: 10px 20px;
        text-align: center;
        margin: 10px 0;
    '>
        <h3 style='margin: 0; color: {config['color']};'>
            {config['emoji']} Eficiencia: {config['text']}
        </h3>
    </div>
    """, unsafe_allow_html=True)


def render_metric_card(title: str, value: str, icon: str = "📊") -> None:
    """
    Renderiza una tarjeta de métrica.
    
    Args:
        title: Título de la métrica
        value: Valor a mostrar
        icon: Emoji o ícono
    """
    st.markdown(f"""
    <div style='
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    '>
        <div style='font-size: 2em;'>{icon}</div>
        <div style='font-size: 0.9em; color: #6c757d; margin-top: 5px;'>{title}</div>
        <div style='font-size: 1.5em; font-weight: bold; margin-top: 10px;'>{value}</div>
    </div>
    """, unsafe_allow_html=True)


def render_step_by_step(steps: list[str]) -> None:
    """
    Renderiza análisis paso a paso con mejor formato.
    
    Args:
        steps: Lista de pasos del análisis
    """
    st.subheader("📋 Análisis Paso a Paso")
    
    for i, step in enumerate(steps, 1):
        with st.container():
            col1, col2 = st.columns([0.1, 0.9])
            with col1:
                st.markdown(f"**{i}**")
            with col2:
                st.markdown(step)
            
            if i < len(steps):
                st.markdown("---")


def render_info_box(title: str, content: str, box_type: str = "info") -> None:
    """
    Renderiza un cuadro de información.
    
    Args:
        title: Título del cuadro
        content: Contenido
        box_type: Tipo (info, success, warning, error)
    """
    colors = {
        "info": {"bg": "#d1ecf1", "border": "#0c5460", "icon": "ℹ️"},
        "success": {"bg": "#d4edda", "border": "#155724", "icon": "✅"},
        "warning": {"bg": "#fff3cd", "border": "#856404", "icon": "⚠️"},
        "error": {"bg": "#f8d7da", "border": "#721c24", "icon": "❌"}
    }
    
    config = colors.get(box_type, colors["info"])
    
    st.markdown(f"""
    <div style='
        background-color: {config['bg']};
        border-left: 5px solid {config['border']};
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    '>
        <strong>{config['icon']} {title}</strong><br/>
        {content}
    </div>
    """, unsafe_allow_html=True)


def render_code_block(code: str, language: str = "text") -> None:
    """
    Renderiza un bloque de código con mejor formato.
    
    Args:
        code: Código a mostrar
        language: Lenguaje para syntax highlighting
    """
    st.code(code, language=language)


def render_section_header(title: str, icon: str = "") -> None:
    """
    Renderiza un encabezado de sección con estilo.
    
    Args:
        title: Título de la sección
        icon: Emoji o ícono opcional
    """
    icon_part = f"{icon} " if icon else ""
    st.markdown(f"### {icon_part}{title}")
    st.markdown("---")
