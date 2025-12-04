"""
Galería de ejemplos de algoritmos para análisis.
"""

ALGORITHM_EXAMPLES = {
    "Bubble Sort": {
        "code": """FOR i = 1 TO n-1 DO
    FOR j = 1 TO n-i DO
        IF A[j] > A[j+1] THEN
            swap(A[j], A[j+1])
        END IF
    END FOR
END FOR""",
        "description": "Algoritmo de ordenamiento por burbuja (O(n²))",
        "category": "Ordenamiento"
    },
    
    "Búsqueda Binaria": {
        "code": """FUNCTION binary_search(A, n, x)
    low = 1
    high = n
    WHILE low <= high DO
        mid = (low + high) / 2
        IF A[mid] = x THEN
            RETURN mid
        ELSE IF A[mid] < x THEN
            low = mid + 1
        ELSE
            high = mid - 1
        END IF
    END WHILE
    RETURN -1
END FUNCTION""",
        "description": "Búsqueda en arreglo ordenado (O(log n))",
        "category": "Búsqueda"
    },
    
    "Fibonacci Recursivo": {
        "code": """FUNCTION fibonacci(n)
    IF n <= 1 THEN
        RETURN n
    ELSE
        RETURN fibonacci(n-1) + fibonacci(n-2)
    END IF
END FUNCTION""",
        "description": "Cálculo recursivo de Fibonacci (O(2ⁿ))",
        "category": "Recursión"
    },
    
    "Merge Sort": {
        "code": """FUNCTION merge_sort(A, p, r)
    IF p < r THEN
        q = (p + r) / 2
        merge_sort(A, p, q)
        merge_sort(A, q+1, r)
        merge(A, p, q, r)
    END IF
END FUNCTION

FUNCTION merge(A, p, q, r)
    n1 = q - p + 1
    n2 = r - q
    FOR i = 1 TO n1 DO
        L[i] = A[p + i - 1]
    END FOR
    FOR j = 1 TO n2 DO
        R[j] = A[q + j]
    END FOR
    i = 1
    j = 1
    k = p
    WHILE i <= n1 AND j <= n2 DO
        IF L[i] <= R[j] THEN
            A[k] = L[i]
            i = i + 1
        ELSE
            A[k] = R[j]
            j = j + 1
        END IF
        k = k + 1
    END WHILE
END FUNCTION""",
        "description": "Ordenamiento por mezcla (O(n log n))",
        "category": "Ordenamiento"
    },
    
    "Búsqueda Lineal": {
        "code": """FUNCTION linear_search(A, n, x)
    FOR i = 1 TO n DO
        IF A[i] = x THEN
            RETURN i
        END IF
    END FOR
    RETURN -1
END FUNCTION""",
        "description": "Búsqueda secuencial en arreglo (O(n))",
        "category": "Búsqueda"
    },
    
    "Selection Sort": {
        "code": """FOR i = 1 TO n-1 DO
    min_idx = i
    FOR j = i+1 TO n DO
        IF A[j] < A[min_idx] THEN
            min_idx = j
        END IF
    END FOR
    swap(A[i], A[min_idx])
END FOR""",
        "description": "Ordenamiento por selección (O(n²))",
        "category": "Ordenamiento"
    },
    
    "Búsqueda del Máximo": {
        "code": """FUNCTION find_max(A, n)
    max = A[1]
    FOR i = 2 TO n DO
        IF A[i] > max THEN
            max = A[i]
        END IF
    END FOR
    RETURN max
END FUNCTION""",
        "description": "Encontrar el elemento máximo (O(n))",
        "category": "Búsqueda"
    },
    
    "Factorial Recursivo": {
        "code": """FUNCTION factorial(n)
    IF n = 0 OR n = 1 THEN
        RETURN 1
    ELSE
        RETURN n * factorial(n-1)
    END IF
END FUNCTION""",
        "description": "Cálculo recursivo del factorial (O(n))",
        "category": "Recursión"
    },
    
    "Suma de Matriz": {
        "code": """FUNCTION matrix_sum(A, n, m)
    sum = 0
    FOR i = 1 TO n DO
        FOR j = 1 TO m DO
            sum = sum + A[i][j]
        END FOR
    END FOR
    RETURN sum
END FUNCTION""",
        "description": "Suma de elementos de una matriz (O(n×m))",
        "category": "Matrices"
    },
    
    "Quick Sort": {
        "code": """FUNCTION quick_sort(A, low, high)
    IF low < high THEN
        pi = partition(A, low, high)
        quick_sort(A, low, pi-1)
        quick_sort(A, pi+1, high)
    END IF
END FUNCTION

FUNCTION partition(A, low, high)
    pivot = A[high]
    i = low - 1
    FOR j = low TO high-1 DO
        IF A[j] < pivot THEN
            i = i + 1
            swap(A[i], A[j])
        END IF
    END FOR
    swap(A[i+1], A[high])
    RETURN i + 1
END FUNCTION""",
        "description": "Ordenamiento rápido (O(n log n) promedio, O(n²) peor caso)",
        "category": "Ordenamiento"
    }
}


def get_all_examples():
    """Retorna todos los ejemplos disponibles."""
    return ALGORITHM_EXAMPLES


def get_example_by_name(name: str):
    """Retorna un ejemplo específico por nombre."""
    return ALGORITHM_EXAMPLES.get(name)


def get_examples_by_category(category: str):
    """Retorna ejemplos filtrados por categoría."""
    return {
        name: data 
        for name, data in ALGORITHM_EXAMPLES.items() 
        if data["category"] == category
    }


def get_categories():
    """Retorna todas las categorías disponibles."""
    categories = set()
    for data in ALGORITHM_EXAMPLES.values():
        categories.add(data["category"])
    return sorted(list(categories))
