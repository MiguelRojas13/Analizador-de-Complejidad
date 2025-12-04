"""
Prompts para los diferentes análisis del sistema.
"""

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
    "summary": "Resumen en 2-3 oraciones",
    "efficiency_badge": "optimal|efficient|acceptable|inefficient"
}
"""

ANALYSIS_USER_PROMPT_TEMPLATE = """
Analiza el siguiente pseudocódigo y determina su complejidad:

{pseudocode}

Recuerda:
- Identifica ciclos anidados y su impacto
- Si hay recursión, plantea y resuelve la recurrencia
- Justifica cada paso de tu análisis
"""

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

Responde SOLO con el código Mermaid, sin explicaciones adicionales.
"""

DIAGRAM_USER_PROMPT_TEMPLATE = """
Genera un diagrama de flujo Mermaid para este pseudocódigo:

{pseudocode}
"""

CHAT_SYSTEM_PROMPT_TEMPLATE = """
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


def get_analysis_prompt(pseudocode: str) -> tuple[str, str]:
    """
    Obtiene el prompt de análisis formateado.

    Args:
        pseudocode: Código a analizar

    Returns:
        Tupla (system_prompt, user_prompt)
    """
    return (
        ANALYSIS_SYSTEM_PROMPT,
        ANALYSIS_USER_PROMPT_TEMPLATE.format(pseudocode=pseudocode)
    )


def get_diagram_prompt(pseudocode: str) -> tuple[str, str]:
    """
    Obtiene el prompt para generar diagrama.

    Args:
        pseudocode: Código a diagramar

    Returns:
        Tupla (system_prompt, user_prompt)
    """
    return (
        DIAGRAM_SYSTEM_PROMPT,
        DIAGRAM_USER_PROMPT_TEMPLATE.format(pseudocode=pseudocode)
    )


def get_chat_prompt(
    question: str,
    pseudocode: str,
    complexity: str,
    algorithm_type: str,
    pattern: str,
    recurrence: str
) -> tuple[str, str]:
    """
    Obtiene el prompt para chat interactivo.

    Args:
        question: Pregunta del usuario
        pseudocode: Código analizado
        complexity: Complejidad detectada
        algorithm_type: Tipo de algoritmo
        pattern: Patrón detectado
        recurrence: Relación de recurrencia

    Returns:
        Tupla (system_prompt, user_prompt)
    """
    system_prompt = CHAT_SYSTEM_PROMPT_TEMPLATE.format(
        pseudocode=pseudocode,
        complexity=complexity,
        algorithm_type=algorithm_type,
        pattern=pattern or "No detectado",
        recurrence=recurrence or "No aplica"
    )

    return (system_prompt, question)
