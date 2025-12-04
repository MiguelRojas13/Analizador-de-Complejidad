"""
Orquestador principal del análisis de complejidad.
"""

from typing import Optional
from app.core.models import AnalysisResult, ComplexityNotation, AlgorithmType, PatternType, EfficiencyBadge
from app.core.parser import PseudocodeParser
from app.core.prompts import get_analysis_prompt, get_diagram_prompt, get_chat_prompt
from app.llm.base import BaseLLMClient


class ComplexityAnalyzer:
    """Orquestador principal del análisis de complejidad."""

    def __init__(self, llm_client: BaseLLMClient):
        """
        Inicializa el analizador.

        Args:
            llm_client: Cliente LLM a utilizar
        """
        self.llm_client = llm_client
        self.parser = PseudocodeParser()

    def analyze(self, pseudocode: str) -> AnalysisResult:
        """
        Analiza el pseudocódigo y retorna el resultado completo.

        Args:
            pseudocode: Código en pseudocódigo a analizar

        Returns:
            AnalysisResult con complejidades, explicación y diagrama

        Raises:
            ValueError: Si el pseudocódigo no es válido
        """
        # 1. Validar pseudocódigo
        validation = self.parser.validate(pseudocode)
        if not validation.is_valid:
            raise ValueError(f"Pseudocódigo inválido: {', '.join(validation.errors)}")

        # 2. Obtener análisis del LLM
        system_prompt, user_prompt = get_analysis_prompt(pseudocode)
        
        try:
            response_data = self.llm_client.complete_json(system_prompt, user_prompt)
        except Exception as e:
            raise ValueError(f"Error al analizar con LLM: {str(e)}")

        # 3. Parsear respuesta
        try:
            complexity = ComplexityNotation(**response_data['complexity'])
            
            # Determinar efficiency badge si no viene en la respuesta
            efficiency_badge = response_data.get('efficiency_badge')
            if not efficiency_badge:
                efficiency_badge = self._determine_efficiency(complexity.big_o)
            
            algorithm_type = AlgorithmType(response_data['algorithm_type'])
            
            # Parsear patrón detectado
            pattern_str = response_data.get('pattern_detected')
            pattern_detected = None
            if pattern_str and pattern_str != 'null':
                try:
                    pattern_detected = PatternType(pattern_str)
                except ValueError:
                    pattern_detected = None

            # 4. Generar diagrama
            diagram_mermaid = self.get_diagram(pseudocode)

            # 5. Construir resultado
            result = AnalysisResult(
                pseudocode=pseudocode,
                complexity=complexity,
                algorithm_type=algorithm_type,
                pattern_detected=pattern_detected,
                step_by_step=response_data.get('step_by_step', []),
                recurrence_relation=response_data.get('recurrence_relation'),
                diagram_mermaid=diagram_mermaid,
                efficiency_badge=EfficiencyBadge(efficiency_badge),
                summary=response_data.get('summary', '')
            )

            return result

        except KeyError as e:
            raise ValueError(f"Respuesta del LLM incompleta: falta el campo {str(e)}")
        except Exception as e:
            raise ValueError(f"Error procesando respuesta del LLM: {str(e)}")

    def chat(self, question: str, context: AnalysisResult) -> str:
        """
        Responde preguntas sobre un análisis previo.

        Args:
            question: Pregunta del usuario
            context: Resultado del análisis previo

        Returns:
            Respuesta del LLM
        """
        system_prompt, user_prompt = get_chat_prompt(
            question=question,
            pseudocode=context.pseudocode,
            complexity=f"O: {context.complexity.big_o}, Ω: {context.complexity.big_omega}, Θ: {context.complexity.big_theta}",
            algorithm_type=context.algorithm_type,
            pattern=context.pattern_detected if context.pattern_detected else "No detectado",
            recurrence=context.recurrence_relation or "No aplica"
        )

        response = self.llm_client.complete(system_prompt, user_prompt, temperature=0.5)
        return response

    def get_diagram(self, pseudocode: str) -> str:
        """
        Genera código Mermaid para el diagrama de flujo.

        Args:
            pseudocode: Código a diagramar

        Returns:
            String con código Mermaid
        """
        system_prompt, user_prompt = get_diagram_prompt(pseudocode)
        
        try:
            response = self.llm_client.complete(system_prompt, user_prompt, temperature=0.2)
            
            # Limpiar respuesta (remover backticks si existen)
            cleaned = response.strip()
            if cleaned.startswith('```'):
                # Remover ```mermaid ... ```
                lines = cleaned.split('\n')
                if lines[0].startswith('```'):
                    lines = lines[1:]
                if lines[-1].strip() == '```':
                    lines = lines[:-1]
                cleaned = '\n'.join(lines)
            
            return cleaned
        except Exception as e:
            # Diagrama por defecto en caso de error
            return f"""flowchart TD
    A([Inicio]) --> B[Error generando diagrama]
    B --> C([Fin])
    
    style A fill:#90EE90
    style C fill:#FFB6C1
"""

    def _determine_efficiency(self, big_o: str) -> str:
        """
        Determina el badge de eficiencia basado en la notación Big O.

        Args:
            big_o: Notación Big O

        Returns:
            Tipo de eficiencia
        """
        big_o_lower = big_o.lower()
        
        if 'o(1)' in big_o_lower or 'o(log' in big_o_lower:
            return 'optimal'
        elif 'o(n)' in big_o_lower and 'log' not in big_o_lower and '²' not in big_o_lower:
            return 'efficient'
        elif 'o(n log n)' in big_o_lower:
            return 'efficient'
        elif 'o(n²)' in big_o_lower or 'o(n³)' in big_o_lower:
            return 'acceptable'
        else:
            return 'inefficient'
