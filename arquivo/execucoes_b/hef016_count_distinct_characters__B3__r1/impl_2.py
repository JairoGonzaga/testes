def count_distinct_characters(string: str) -> int:
    # Estratégia alternativa: normalizar cada caractere para caixa baixa e
    # construir um conjunto via redução com operador de união de bits em
    # uma tabela de presença por código Unicode (sem usar set() diretamente).
    seen = {}
    for ch in string:
        key = ch.lower()
        seen[key] = True
    return len(seen)
