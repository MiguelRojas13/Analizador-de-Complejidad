"""
Cliente para Groq API (Llama 3.3 70B).
"""

from groq import Groq
from app.llm.base import BaseLLMClient


class GroqClient(BaseLLMClient):
    """Cliente para Groq API (Llama 3.3 70B)."""

    MODEL = "llama-3.3-70b-versatile"

    def __init__(self, api_key: str):
        """
        Inicializa el cliente Groq.

        Args:
            api_key: Clave API de Groq
        """
        self.client = Groq(api_key=api_key)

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
        enhanced_system_prompt = (
            system_prompt +
            "\n\nIMPORTANTE: Responde ÚNICAMENTE con JSON válido, sin texto adicional."
        )

        response = self.complete(
            enhanced_system_prompt,
            user_prompt,
            temperature=0.1
        )

        # Limpiar y parsear JSON
        return self._parse_json(response)
