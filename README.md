# Analizador de Complejidades

Un sistema web que analiza algoritmos escritos en pseudocódigo y determina automáticamente su complejidad computacional (O, Ω, Θ) utilizando un LLM como motor de análisis.

## 1. Descripción del Proyecto

### 1.1 ¿Qué es?
Un sistema web que analiza algoritmos escritos en pseudocódigo y determina automáticamente su complejidad computacional (O, Ω, Θ) utilizando un LLM como motor de análisis.

### 1.2 Características principales

✅ Análisis de complejidad en notación O, Ω, Θ
✅ Soporte para algoritmos iterativos y recursivos
✅ Diagramas de flujo automáticos
✅ Chat interactivo para preguntas
✅ Galería de algoritmos de ejemplo
✅ Gráfica comparativa de complejidades

### 1.3 Usuarios objetivo
Estudiantes de Análisis y Diseño de Algoritmos que necesitan entender y calcular complejidades algorítmicas.

## 2. Stack Tecnológico

### 2.1 Tecnologías seleccionadas

| Capa | Tecnología | Versión | Justificación |
|------|------------|---------|---------------|
| Lenguaje | Python | 3.11+ | Ecosistema rico, fácil integración con IA |
| Framework Web | Streamlit | 1.28+ | Desarrollo rápido, componentes de chat nativos |
| LLM Provider | Groq | API v1 | Gratis, rápido (Llama 3.3 70B) |
| LLM Alternativo | Google AI | API v1 | Gemini 1.5 Flash como backup |
| Diagramas | Mermaid | 10.x | Generación desde texto, integración fácil |
| Gráficas | Plotly | 5.18+ | Interactivas, profesionales |
| Parser auxiliar | Lark | 1.1+ | Para tokenización básica del pseudocódigo |
| Variables entorno | python-dotenv | 1.0+ | Manejo seguro de API keys |
| HTTP Client | httpx | 0.25+ | Async, moderno |

### 2.2 APIs externas

| Servicio | Endpoint | Límites gratis |
|----------|----------|----------------|
| Groq | api.groq.com/openai/v1/chat/completions | 30 req/min, 14,400 req/día |
| Google AI | generativelanguage.googleapis.com | 60 req/min, 1,500 req/día |

### 2.3 Dependencias (requirements.txt)

Ver [requirements.txt](requirements.txt) para la lista completa de dependencias.

## 3. Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND                                    │
│                           (Streamlit UI)                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │   Editor    │  │  Resultados │  │  Diagramas  │  │    Chat     │    │
│  │ Pseudocódigo│  │  Análisis   │  │   Mermaid   │  │ Interactivo │    │
│  └──────┬──────┘  └──────▲──────┘  └──────▲──────┘  └──────┬──────┘    │
│         │                │                │                │            │
└─────────┼────────────────┼────────────────┼────────────────┼────────────┘
          │                │                │                │
          ▼                │                │                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              BACKEND                                     │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                         ANALYZER (Orquestador)                    │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐   │   │
│  │  │   Parser    │  │   Prompt    │  │    Response Parser      │   │   │
│  │  │ Pseudocódigo│─▶│   Builder   │─▶│  (JSON → Objetos)       │   │   │
│  │  └─────────────┘  └──────┬──────┘  └─────────────────────────┘   │   │
│  └──────────────────────────┼───────────────────────────────────────┘   │
│                             │                                            │
│                             ▼                                            │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                        LLM CLIENT                                 │   │
│  │  ┌─────────────────┐         ┌─────────────────┐                 │   │
│  │  │   Groq Client   │   OR    │  Google Client  │                 │   │
│  │  │  (Llama 3.3)    │         │ (Gemini Flash)  │                 │   │
│  │  └────────┬────────┘         └────────┬────────┘                 │   │
│  └───────────┼───────────────────────────┼──────────────────────────┘   │
│              │                           │                               │
└──────────────┼───────────────────────────┼───────────────────────────────┘
               │                           │
               ▼                           ▼
        ┌─────────────┐             ┌─────────────┐
        │  GROQ API   │             │ GOOGLE API  │
        │  (Externo)  │             │  (Externo)  │
        └─────────────┘             └─────────────┘
```

## 4. Patrones de Diseño

### 4.1 Arquitectura en Capas
Se utiliza una arquitectura en capas con los siguientes patrones:

| Patrón | Uso |
|--------|-----|
| Strategy | Para intercambiar entre proveedores de LLM (Groq/Google) |
| Facade | El Analyzer actúa como fachada simplificando la complejidad |
| Observer | Streamlit session_state para manejar estado reactivo |
| Template Method | Base class para clientes LLM |

## 5. Diseño de Módulos

### 5.1 Módulo: core/analyzer.py
**Responsabilidad**: Orquestar todo el proceso de análisis.

```python
# Interfaz pública
class ComplexityAnalyzer:
    """Orquestador principal del análisis de complejidad."""

    def __init__(self, llm_provider: str = "groq"):
        """
        Args:
            llm_provider: "groq" o "google"
        """
        pass

    def analyze(self, pseudocode: str) -> AnalysisResult:
        """
        Analiza el pseudocódigo y retorna el resultado completo.

        Args:
            pseudocode: Código en pseudocódigo a analizar

        Returns:
            AnalysisResult con complejidades, explicación y diagrama
        """
        pass

    def chat(self, question: str, context: AnalysisResult) -> str:
        """
        Responde preguntas sobre un análisis previo.

        Args:
            question: Pregunta del usuario
            context: Resultado del análisis previo

        Returns:
            Respuesta del LLM
        """
        pass

    def get_diagram(self, pseudocode: str) -> str:
        """
        Genera código Mermaid para el diagrama de flujo.

        Args:
            pseudocode: Código a diagramar

        Returns:
            String con código Mermaid
        """
        pass
```

### 5.2 Módulo: core/parser.py
**Responsabilidad**: Tokenizar y validar pseudocódigo.

```python
# Interfaz pública
class PseudocodeParser:
    """Parser básico para validar y estructurar pseudocódigo."""

    def validate(self, code: str) -> ValidationResult:
        """
        Valida sintaxis básica del pseudocódigo.

        Returns:
            ValidationResult con is_valid y errores si hay
        """
        pass

    def tokenize(self, code: str) -> list[Token]:
        """
        Tokeniza el pseudocódigo para análisis.

        Returns:
            Lista de tokens identificados
        """
        pass

    def extract_structures(self, code: str) -> list[Structure]:
        """
        Identifica estructuras (FOR, WHILE, IF, recursión).

        Returns:
            Lista de estructuras encontradas con su nivel de anidamiento
        """
        pass
```

### 5.3 Módulo: core/complexity.py
**Responsabilidad**: Modelos de datos para complejidades.

```python
from pydantic import BaseModel
from enum import Enum

class ComplexityClass(Enum):
    """Clases de complejidad conocidas."""
    CONSTANT = "O(1)"
    LOGARITHMIC = "O(log n)"
    LINEAR = "O(n)"
    LINEARITHMIC = "O(n log n)"
    QUADRATIC = "O(n²)"
    CUBIC = "O(n³)"
    EXPONENTIAL = "O(2ⁿ)"
    FACTORIAL = "O(n!)"

class ComplexityNotation(BaseModel):
    """Representa una notación de complejidad."""
    big_o: str           # Peor caso: O(n²)
    big_omega: str       # Mejor caso: Ω(n)
    big_theta: str       # Caso promedio: Θ(n log n)
    tight_bound: str     # Cota fuerte si aplica

class AnalysisResult(BaseModel):
    """Resultado completo del análisis."""
    pseudocode: str                      # Código original
    complexity: ComplexityNotation       # Notaciones calculadas
    algorithm_type: str                  # "iterativo" | "recursivo" | "mixto"
    pattern_detected: str | None         # "Divide y Vencerás", "Greedy", etc.
    step_by_step: list[str]              # Explicación paso a paso
    recurrence_relation: str | None      # T(n) = 2T(n/2) + n si aplica
    diagram_mermaid: str                 # Código Mermaid del diagrama
    efficiency_badge: str                # "optimal" | "acceptable" | "inefficient"
    summary: str                         # Resumen ejecutivo

class ChatMessage(BaseModel):
    """Mensaje del chat."""
    role: str            # "user" | "assistant"
    content: str
    timestamp: datetime
```

### 5.4 Módulo: llm/base.py
**Responsabilidad**: Interfaz abstracta para proveedores LLM.

```python
from abc import ABC, abstractmethod

class BaseLLMClient(ABC):
    """Clase base para clientes de LLM."""

    @abstractmethod
    def complete(self,
                 system_prompt: str,
                 user_prompt: str,
                 temperature: float = 0.3) -> str:
        """
        Genera una respuesta del LLM.

        Args:
            system_prompt: Instrucciones del sistema
            user_prompt: Mensaje del usuario
            temperature: Creatividad (0-1)

        Returns:
            Texto de respuesta
        """
        pass

    @abstractmethod
    def complete_json(self,
                      system_prompt: str,
                      user_prompt: str) -> dict:
        """
        Genera respuesta forzando formato JSON.

        Returns:
            Diccionario parseado
        """
        pass
```

### 5.5 Módulo: llm/groq_client.py
**Responsabilidad**: Implementación del cliente Groq.

```python
class GroqClient(BaseLLMClient):
    """Cliente para Groq API (Llama 3.3 70B)."""

    MODEL = "llama-3.3-70b-versatile"

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def complete(self, system_prompt: str, user_prompt: str,
                 temperature: float = 0.3) -> str:
        response = self.client.chat.completions.create(
            model=self.MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=4096
        )
        return response.choices[0].message.content

    def complete_json(self, system_prompt: str, user_prompt: str) -> dict:
        response = self.complete(
            system_prompt + "\n\nRespide ÚNICAMENTE en JSON válido.",
            user_prompt,
            temperature=0.1
        )
        # Limpiar y parsear JSON
        return self._parse_json(response)
```

### 5.6 Módulo: ui/chat.py
**Responsabilidad**: Componente de chat interactivo.

```python
import streamlit as st

class ChatComponent:
    """Componente de chat interactivo."""

    def __init__(self, analyzer: ComplexityAnalyzer):
        self.analyzer = analyzer
        self._init_session_state()

    def _init_session_state(self):
        """Inicializa el estado de la sesión para el chat."""
        if "messages" not in st.session_state:
            st.session_state.messages = []
        if "analysis_context" not in st.session_state:
            st.session_state.analysis_context = None

    def render(self):
        """Renderiza el componente de chat."""
        st.subheader("💬 Chat sobre el análisis")

        # Verificar que hay un análisis previo
        if not st.session_state.analysis_context:
            st.info("Primero analiza un algoritmo para poder hacer preguntas.")
            return

        # Mostrar historial de mensajes
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        # Input del usuario
        if prompt := st.chat_input("Pregunta sobre el análisis..."):
            # Agregar mensaje del usuario
            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            with st.chat_message("user"):
                st.write(prompt)

            # Obtener respuesta
            with st.chat_message("assistant"):
                with st.spinner("Pensando..."):
                    response = self.analyzer.chat(
                        question=prompt,
                        context=st.session_state.analysis_context
                    )
                    st.write(response)

            # Guardar respuesta
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

    def set_context(self, analysis: AnalysisResult):
        """Establece el contexto del análisis para el chat."""
        st.session_state.analysis_context = analysis
        st.session_state.messages = []  # Limpiar chat anterior
```

### 5.7 Módulo: ui/diagrams.py
**Responsabilidad**: Generación y renderizado de diagramas.

```python
import streamlit as st
from streamlit_mermaid import st_mermaid

class DiagramComponent:
    """Componente para diagramas de flujo."""

    @staticmethod
    def render_flowchart(mermaid_code: str):
        """Renderiza diagrama de flujo."""
        st.subheader("📊 Diagrama de Flujo")
        st_mermaid(mermaid_code)

    @staticmethod
    def render_complexity_chart(complexity: str):
        """Renderiza gráfica comparativa de complejidades."""
        import plotly.graph_objects as go
        import numpy as np

        n = np.linspace(1, 100, 100)

        complexities = {
            "O(1)": np.ones_like(n),
            "O(log n)": np.log2(n),
            "O(n)": n,
            "O(n log n)": n * np.log2(n),
            "O(n²)": n ** 2,
            "O(2ⁿ)": np.minimum(2 ** n, 10000)  # Cap para visualización
        }

        fig = go.Figure()

        for name, values in complexities.items():
            is_current = name in complexity
            fig.add_trace(go.Scatter(
                x=n, y=values, name=name,
                line=dict(
                    width=4 if is_current else 2,
                    dash='solid' if is_current else 'dot'
                ),
                opacity=1.0 if is_current else 0.5
            ))

        fig.update_layout(
            title="Comparación de Complejidades",
            xaxis_title="Tamaño de entrada (n)",
            yaxis_title="Operaciones",
            yaxis_type="log",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)
```

## 6. Diseño de Prompts LLM

### 6.1 Prompt principal de análisis

```python
ANALYSIS_SYSTEM_PROMPT = """
Eres un experto en análisis de algoritmos y complejidad computacional.
Tu tarea es analizar pseudocódigo y determinar su complejidad.

REGLAS ESTRICTAS:
1. Analiza SOLO el código proporcionado
2. Identifica TODAS las estructuras: FOR, WHILE, REPEAT, IF, recursión
3. Calcula complejidad para PEOR, MEJOR y CASO PROMEDIO
4. Usa notación correcta: O (peor), Ω (mejor), Θ (promedio)
5. Proporciona cotas fuertes cuando sea posible
6. Para recursión, escribe la relación de recurrencia T(n)
7. Explica paso a paso tu razonamiento

FORMATO DE RESPUESTA (JSON):
{
    "complexity": {
        "big_o": "O(...)",
        "big_omega": "Ω(...)",
        "big_theta": "Θ(...)",
        "tight_bound": "..."
    },
    "algorithm_type": "iterativo|recursivo|mixto",
    "pattern_detected": "Divide y Vencerás|Greedy|Programación Dinámica|Fuerza Bruta|null",
    "recurrence_relation": "T(n) = ... | null",
    "step_by_step": [
        "Paso 1: ...",
        "Paso 2: ...",
        "..."
    ],
    "summary": "Resumen en 2-3 oraciones"
}
"""

ANALYSIS_USER_PROMPT = """
Analiza el siguiente pseudocódigo y determina su complejidad:

{pseudocode}

Recuerda:
- Identifica ciclos anidados y su impacto
- Si hay recursión, plantea y resuelve la recurrencia
- Justifica cada paso de tu análisis
"""
```

### 6.2 Prompt para generación de diagrama

```python
DIAGRAM_SYSTEM_PROMPT = """
Eres un experto en crear diagramas de flujo en formato Mermaid.
Genera diagramas claros y profesionales para pseudocódigo.

REGLAS:
1. Usa sintaxis Mermaid válida (flowchart TD)
2. Incluye inicio y fin
3. Usa rombos para decisiones (IF/WHILE)
4. Usa rectángulos para procesos
5. Usa paralelogramos para entrada/salida
6. Colorea según tipo: verde inicio/fin, amarillo decisiones, azul procesos

EJEMPLO DE FORMATO:
```mermaid
flowchart TD
    A([Inicio]) --> B[Proceso]
    B --> C{Decisión}
    C -->|Sí| D[Acción 1]
    C -->|No| E[Acción 2]
    D --> F([Fin])
    E --> F

    style A fill:#90EE90
    style F fill:#90EE90
    style C fill:#FFE4B5
```
"""

DIAGRAM_USER_PROMPT = """
Genera un diagrama de flujo Mermaid para este pseudocódigo:

{pseudocode}
"""
```

### 6.3 Prompt para el chat interactivo

```python
CHAT_SYSTEM_PROMPT = """
Eres un tutor experto en análisis de algoritmos.
Ayudas a estudiantes a entender el análisis de complejidad.

CONTEXTO DEL ANÁLISIS ACTUAL:
- Pseudocódigo: {pseudocode}
- Complejidad: {complexity}
- Tipo: {algorithm_type}
- Patrón: {pattern}
- Relación de recurrencia: {recurrence}

INSTRUCCIONES:
1. Responde de forma clara y pedagógica
2. Usa ejemplos cuando sea útil
3. Si preguntan "por qué", explica el razonamiento matemático
4. Puedes usar fórmulas matemáticas
5. Sé conciso pero completo
6. Si no sabes algo, dilo honestamente
"""

CHAT_USER_PROMPT = "{question}"
```

### 6.4 Prompt para detección de patrones

```python
PATTERN_SYSTEM_PROMPT = """
Analiza el pseudocódigo e identifica el patrón algorítmico.

PATRONES CONOCIDOS:
- Divide y Vencerás: División recursiva en subproblemas
- Programación Dinámica: Memoización, subproblemas solapados
- Greedy (Voraz): Decisiones locales óptimas
- Backtracking: Exploración con retroceso
- Fuerza Bruta: Exploración exhaustiva
- Búsqueda Binaria: División a la mitad
- Two Pointers: Dos índices moviéndose
- Sliding Window: Ventana deslizante

Responde con JSON:
{
    "pattern": "nombre del patrón o null",
    "confidence": "alta|media|baja",
    "reasoning": "por qué identificaste este patrón"
}
"""
```

## 7. Flujos de Interacción

### 7.1 Flujo de Análisis Principal

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│  Usuario │     │  Parser  │     │   LLM    │     │   UI     │
│          │     │          │     │          │     │          │
└────┬─────┘     └────┬─────┘     └────┬─────┘     └────┬─────┘
     │                │                │                │
     │ 1. Ingresa     │                │                │
     │ pseudocódigo   │                │                │
     │───────────────▶│                │                │
     │                │                │                │
     │                │ 2. Valida y    │                │
     │                │ tokeniza       │                │
     │                │───────────────▶│                │
     │                │                │                │
     │                │ 3. Envía       │                │
     │                │ prompt         │                │
     │                │───────────────▶│                │
     │                │                │                │
     │                │                │ 4. Procesa y   │
     │                │                │ responde JSON  │
     │                │◀───────────────│                │
     │                │                │                │
     │                │ 5. Parsea      │                │
     │                │ respuesta      │                │
     │                │───────────────────────────────▶│
     │                │                │                │
     │ 6. Muestra     │                │                │
     │ resultados     │                │                │
     │◀───────────────────────────────────────────────│
     │                │                │                │
```

### 7.2 Flujo de Chat Interactivo

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│  Usuario │     │  Chat    │     │   LLM    │
│          │     │ Component│     │          │
└────┬─────┘     └────┬─────┘     └────┬─────┘
     │                │                │
     │ 1. Hace        │                │
     │ pregunta       │                │
     │───────────────▶│                │
     │                │                │
     │                │ 2. Construye   │
     │                │ prompt con     │
     │                │ contexto       │
     │                │───────────────▶│
     │                │                │
     │                │ 3. Respuesta   │
     │                │◀───────────────│
     │                │                │
     │ 4. Muestra     │                │
     │ respuesta      │                │
     │◀───────────────│                │
     │                │                │
```

## 8. Modelos de Datos Completos

### 8.1 Esquema completo (Pydantic)

```python
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from enum import Enum

# ─── ENUMS ───────────────────────────────────────────────────────

class AlgorithmType(str, Enum):
    ITERATIVE = "iterativo"
    RECURSIVE = "recursivo"
    MIXED = "mixto"

class PatternType(str, Enum):
    DIVIDE_CONQUER = "Divide y Vencerás"
    DYNAMIC_PROGRAMMING = "Programación Dinámica"
    GREEDY = "Greedy (Voraz)"
    BACKTRACKING = "Backtracking"
    BRUTE_FORCE = "Fuerza Bruta"
    BINARY_SEARCH = "Búsqueda Binaria"
    TWO_POINTERS = "Two Pointers"
    SLIDING_WINDOW = "Sliding Window"
    NONE = None

class EfficiencyBadge(str, Enum):
    OPTIMAL = "optimal"          # O(1), O(log n)
    EFFICIENT = "efficient"      # O(n), O(n log n)
    ACCEPTABLE = "acceptable"    # O(n²)
    INEFFICIENT = "inefficient"  # O(2ⁿ), O(n!)

class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

# ─── MODELOS PRINCIPALES ─────────────────────────────────────────

class ComplexityNotation(BaseModel):
    """Notaciones de complejidad."""
    big_o: str = Field(..., description="Peor caso", example="O(n²)")
    big_omega: str = Field(..., description="Mejor caso", example="Ω(n)")
    big_theta: str = Field(..., description="Caso promedio", example="Θ(n log n)")
    tight_bound: Optional[str] = Field(None, description="Cota fuerte")

class ValidationResult(BaseModel):
    """Resultado de validación del parser."""
    is_valid: bool
    errors: list[str] = []
    warnings: list[str] = []
    line_count: int = 0

class Token(BaseModel):
    """Token del pseudocódigo."""
    type: str          # KEYWORD, IDENTIFIER, OPERATOR, etc.
    value: str
    line: int
    column: int

class Structure(BaseModel):
    """Estructura identificada en el código."""
    type: Literal["FOR", "WHILE", "REPEAT", "IF", "RECURSION", "CALL"]
    start_line: int
    end_line: int
    nesting_level: int
    details: dict = {}

class AnalysisResult(BaseModel):
    """Resultado completo del análisis."""
    # Identificador
    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    timestamp: datetime = Field(default_factory=datetime.now)

    # Input
    pseudocode: str

    # Complejidad
    complexity: ComplexityNotation

    # Clasificación
    algorithm_type: AlgorithmType
    pattern_detected: Optional[PatternType] = None

    # Análisis detallado
    step_by_step: list[str]
    recurrence_relation: Optional[str] = None

    # Visualización
    diagram_mermaid: str
    efficiency_badge: EfficiencyBadge

    # Resumen
    summary: str

    class Config:
        use_enum_values = True

class ChatMessage(BaseModel):
    """Mensaje del chat."""
    role: MessageRole
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)

class ChatSession(BaseModel):
    """Sesión de chat completa."""
    analysis_context: Optional[AnalysisResult] = None
    messages: list[ChatMessage] = []

class AppState(BaseModel):
    """Estado global de la aplicación."""
    current_pseudocode: str = ""
    last_analysis: Optional[AnalysisResult] = None
    chat_session: ChatSession = ChatSession()
    selected_example: Optional[str] = None
    llm_provider: Literal["groq", "google"] = "groq"
    theme: Literal["light", "dark"] = "dark"
```

## 9. Plan de Implementación

```
┌─────────────────────────────────────────────────────────────────────┐
│                    PLAN DE IMPLEMENTACIÓN                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  SEMANA 1: Infraestructura Base                                     │
│  ════════════════════════════════                                    │
│  □ Día 1-2: Setup proyecto, estructura carpetas, dependencias       │
│  □ Día 3-4: Implementar clientes LLM (Groq + Google)                │
│  □ Día 5-6: Diseñar y probar prompts principales                    │
│  □ Día 7:   Testing básico de conexión LLM                          │
│                                                                      │
│  SEMANA 2: Core del Analizador                                      │
│  ═══════════════════════════════                                     │
│  □ Día 1-2: Parser básico de pseudocódigo (Lark)                    │
│  □ Día 3-4: Módulo analyzer.py (orquestador)                        │
│  □ Día 5-6: Response parser (JSON → Objetos)                        │
│  □ Día 7:   Integración y pruebas                                   │
│                                                                      │
│  SEMANA 3: Interfaz de Usuario                                      │
│  ══════════════════════════════                                      │
│  □ Día 1-2: Layout principal Streamlit                              │
│  □ Día 3:   Editor de pseudocódigo                                  │
│  □ Día 4:   Visualización de resultados                             │
│  □ Día 5:   Diagramas Mermaid                                       │
│  □ Día 6:   Gráfica Plotly de complejidades                         │
│  □ Día 7:   Chat interactivo                                        │
│                                                                      │
│  SEMANA 4: Pulido y Documentación                                   │
│  ═════════════════════════════════                                   │
│  □ Día 1-2: Galería de ejemplos + pruebas 10 algoritmos             │
│  □ Día 3:   Manejo de errores y edge cases                          │
│  □ Día 4:   Estilos y UX                                            │
│  □ Día 5:   Documentación código                                    │
│  □ Día 6:   README y manual de usuario                              │
│  □ Día 7:   Deploy Streamlit Cloud + video demo                     │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Estructura del Proyecto

```
analizador-complejidades/
├── app/                    # Código principal de la aplicación
│   ├── core/              # Lógica de análisis
│   ├── llm/               # Clientes LLM
│   ├── ui/                # Interfaz de usuario
│   ├── utils/             # Utilidades
│   └── data/              # Datos y ejemplos
├── assets/                # Recursos estáticos
├── tests/                 # Tests unitarios
└── requirements.txt       # Dependencias
```

## Instalación

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus API keys
```

## Uso

```bash
streamlit run app/main.py
```

## Licencia

MIT
