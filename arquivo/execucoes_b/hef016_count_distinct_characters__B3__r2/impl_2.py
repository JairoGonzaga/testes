def count_distinct_characters(string: str) -> int:
    # Estratégia alternativa: normaliza para minúsculas e conta
    # os elementos únicos via conjunto construído a partir de um
    # gerador, sem usar set(string.lower()) diretamente.
    return len({ch for ch in (c.casefold() for c in string)})
