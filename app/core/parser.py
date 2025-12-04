"""
Parser básico para validar y analizar pseudocódigo.
"""

import re
from typing import List
from app.core.models import ValidationResult, Token, Structure


class PseudocodeParser:
    """Parser básico para validar y estructurar pseudocódigo."""

    # Palabras clave comunes en pseudocódigo
    KEYWORDS = {
        'FOR', 'WHILE', 'REPEAT', 'UNTIL', 'IF', 'ELSE', 'THEN',
        'RETURN', 'FUNCTION', 'PROCEDURE', 'BEGIN', 'END',
        'TO', 'DO', 'AND', 'OR', 'NOT'
    }

    def validate(self, code: str) -> ValidationResult:
        """
        Valida sintaxis básica del pseudocódigo.

        Args:
            code: Código a validar

        Returns:
            ValidationResult con is_valid y errores si hay
        """
        errors = []
        warnings = []
        
        if not code or not code.strip():
            errors.append("El código está vacío")
            return ValidationResult(
                is_valid=False,
                errors=errors,
                warnings=warnings,
                line_count=0
            )

        lines = code.strip().split('\n')
        line_count = len(lines)

        # Validaciones básicas
        for i, line in enumerate(lines, 1):
            stripped = line.strip()
            
            # Advertir sobre líneas muy largas
            if len(stripped) > 100:
                warnings.append(f"Línea {i}: Línea muy larga (>{100} caracteres)")

        # El código es válido si no hay errores críticos
        is_valid = len(errors) == 0

        return ValidationResult(
            is_valid=is_valid,
            errors=errors,
            warnings=warnings,
            line_count=line_count
        )

    def tokenize(self, code: str) -> List[Token]:
        """
        Tokeniza el pseudocódigo para análisis.

        Args:
            code: Código a tokenizar

        Returns:
            Lista de tokens identificados
        """
        tokens = []
        lines = code.split('\n')

        for line_num, line in enumerate(lines, 1):
            # Ignorar comentarios (líneas que empiezan con //)
            if line.strip().startswith('//'):
                continue

            # Tokenizar palabras
            words = re.findall(r'\b\w+\b|[^\w\s]', line)
            
            for col, word in enumerate(words):
                # Determinar tipo de token
                if word.upper() in self.KEYWORDS:
                    token_type = "KEYWORD"
                elif word.isdigit():
                    token_type = "NUMBER"
                elif re.match(r'^[a-zA-Z_]\w*$', word):
                    token_type = "IDENTIFIER"
                elif word in '+-*/%=<>':
                    token_type = "OPERATOR"
                else:
                    token_type = "SYMBOL"

                tokens.append(Token(
                    type=token_type,
                    value=word,
                    line=line_num,
                    column=col
                ))

        return tokens

    def extract_structures(self, code: str) -> List[Structure]:
        """
        Identifica estructuras (FOR, WHILE, IF, recursión).

        Args:
            code: Código a analizar

        Returns:
            Lista de estructuras encontradas con su nivel de anidamiento
        """
        structures = []
        lines = code.split('\n')
        nesting_level = 0
        structure_stack = []

        for line_num, line in enumerate(lines, 1):
            stripped = line.strip().upper()

            # Detectar estructuras de control
            if 'FOR' in stripped and ('TO' in stripped or 'IN' in stripped):
                structure = Structure(
                    type="FOR",
                    start_line=line_num,
                    end_line=line_num,  # Se actualizará después
                    nesting_level=nesting_level,
                    details={'original': line.strip()}
                )
                structures.append(structure)
                structure_stack.append(('FOR', len(structures) - 1))
                nesting_level += 1

            elif 'WHILE' in stripped:
                structure = Structure(
                    type="WHILE",
                    start_line=line_num,
                    end_line=line_num,
                    nesting_level=nesting_level,
                    details={'original': line.strip()}
                )
                structures.append(structure)
                structure_stack.append(('WHILE', len(structures) - 1))
                nesting_level += 1

            elif 'REPEAT' in stripped:
                structure = Structure(
                    type="REPEAT",
                    start_line=line_num,
                    end_line=line_num,
                    nesting_level=nesting_level,
                    details={'original': line.strip()}
                )
                structures.append(structure)
                structure_stack.append(('REPEAT', len(structures) - 1))
                nesting_level += 1

            elif 'IF' in stripped:
                structure = Structure(
                    type="IF",
                    start_line=line_num,
                    end_line=line_num,
                    nesting_level=nesting_level,
                    details={'original': line.strip()}
                )
                structures.append(structure)
                structure_stack.append(('IF', len(structures) - 1))
                nesting_level += 1

            # Detectar finales de estructuras
            elif 'END' in stripped or 'UNTIL' in stripped:
                if structure_stack:
                    _, idx = structure_stack.pop()
                    structures[idx].end_line = line_num
                    nesting_level = max(0, nesting_level - 1)

        # Detectar posible recursión (función que se llama a sí misma)
        function_name = None
        function_pattern = r'(?:FUNCTION|PROCEDURE)\s+(\w+)'
        
        for line in lines:
            match = re.search(function_pattern, line, re.IGNORECASE)
            if match:
                function_name = match.group(1)
                break

        if function_name:
            for line_num, line in enumerate(lines, 1):
                if function_name in line and not re.search(function_pattern, line, re.IGNORECASE):
                    structures.append(Structure(
                        type="RECURSION",
                        start_line=line_num,
                        end_line=line_num,
                        nesting_level=0,
                        details={'function': function_name, 'original': line.strip()}
                    ))

        return structures
