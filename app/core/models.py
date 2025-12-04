"""
Modelos de datos para el analizador de complejidades.
"""

from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from enum import Enum
import uuid


# ─── ENUMS ───────────────────────────────────────────────────────

class AlgorithmType(str, Enum):
    """Tipo de algoritmo."""
    ITERATIVE = "iterativo"
    RECURSIVE = "recursivo"
    MIXED = "mixto"


class PatternType(str, Enum):
    """Patrón algorítmico detectado."""
    DIVIDE_CONQUER = "Divide y Vencerás"
    DYNAMIC_PROGRAMMING = "Programación Dinámica"
    GREEDY = "Greedy (Voraz)"
    BACKTRACKING = "Backtracking"
    BRUTE_FORCE = "Fuerza Bruta"
    BINARY_SEARCH = "Búsqueda Binaria"
    TWO_POINTERS = "Two Pointers"
    SLIDING_WINDOW = "Sliding Window"


class EfficiencyBadge(str, Enum):
    """Nivel de eficiencia del algoritmo."""
    OPTIMAL = "optimal"          # O(1), O(log n)
    EFFICIENT = "efficient"      # O(n), O(n log n)
    ACCEPTABLE = "acceptable"    # O(n²)
    INEFFICIENT = "inefficient"  # O(2ⁿ), O(n!)


class MessageRole(str, Enum):
    """Rol del mensaje en el chat."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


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
