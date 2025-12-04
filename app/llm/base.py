"""
Clase base abstracta para clientes LLM.
"""

from abc import ABC, abstractmethod
from typing import Optional


class BaseLLMClient(ABC):
    """Clase base para clientes de LLM."""

    @abstractmethod
    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.3
    ) -> str:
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
    def complete_json(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> dict:
        """
        Genera respuesta forzando formato JSON.

        Args:
            system_prompt: Instrucciones del sistema
            user_prompt: Mensaje del usuario

        Returns:
            Diccionario parseado
        """
        pass

    def _parse_json(self, response: str) -> dict:
        """
        Parsea una respuesta JSON, limpiando markdown si es necesario.

        Args:
            response: Texto de respuesta que puede contener JSON

        Returns:
            Diccionario parseado

        Raises:
            ValueError: Si no se puede parsear el JSON
        """
        import json
        import re

        # Limpiar markdown code blocks si existen
        cleaned = response.strip()

        # Remover ```json ... ``` si existe
        if cleaned.startswith("```"):
            # Encontrar el contenido entre ``` y ```
            match = re.search(r'```(?:json)?\s*\n(.*?)\n```', cleaned, re.DOTALL)
            if match:
                cleaned = match.group(1)

        # Intentar parsear
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"Error parsing JSON: {e}\nResponse: {cleaned[:200]}")
