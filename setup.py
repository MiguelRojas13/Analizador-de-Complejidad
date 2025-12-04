# Setup configuration
from setuptools import setup, find_packages

setup(
    name="analizador-complejidades",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "streamlit>=1.28.0",
        "groq>=0.4.0",
        "google-generativeai>=0.3.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
        "plotly>=5.17.0",
        "matplotlib>=3.7.0",
    ],
    python_requires=">=3.9",
    author="Tu Nombre",
    description="Analizador de complejidad de algoritmos con LLMs",
    keywords="algorithms complexity analysis llm",
)
