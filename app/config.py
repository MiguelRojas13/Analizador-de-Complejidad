"""
Configuración global de la aplicación.
"""

import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


class Config:
    """Configuración de la aplicación."""
    
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    
    # LLM Configuration
    DEFAULT_LLM_PROVIDER = os.getenv("DEFAULT_LLM_PROVIDER", "groq")
    DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", "0.3"))
    DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "4096"))
    
    # Application Configuration
    APP_THEME = os.getenv("APP_THEME", "dark")
    DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"
    
    # Streamlit Configuration
    PAGE_TITLE = "Analizador de Complejidades"
    PAGE_ICON = "📊"
    LAYOUT = "wide"
    
    # UI Configuration
    SIDEBAR_STATE = "expanded"
    
    @classmethod
    def validate(cls) -> tuple[bool, list[str]]:
        """
        Valida la configuración.
        
        Returns:
            Tupla (is_valid, errors)
        """
        errors = []
        
        if not cls.GROQ_API_KEY and not cls.GOOGLE_API_KEY:
            errors.append("No se encontró ninguna API key configurada")
        
        if cls.DEFAULT_TEMPERATURE < 0 or cls.DEFAULT_TEMPERATURE > 1:
            errors.append("Temperature debe estar entre 0 y 1")
        
        if cls.DEFAULT_MAX_TOKENS < 100:
            errors.append("Max tokens debe ser al menos 100")
        
        return len(errors) == 0, errors
    
    @classmethod
    def get_api_key(cls, provider: str) -> str:
        """
        Obtiene la API key para un proveedor específico.
        
        Args:
            provider: Nombre del proveedor (groq o google)
            
        Returns:
            API key
        """
        if provider == "groq":
            return cls.GROQ_API_KEY
        elif provider == "google":
            return cls.GOOGLE_API_KEY
        else:
            raise ValueError(f"Proveedor desconocido: {provider}")


# Crear instancia global de configuración
config = Config()
