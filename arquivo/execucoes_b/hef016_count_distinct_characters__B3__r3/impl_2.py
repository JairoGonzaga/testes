def count_distinct_characters(string: str) -> int:
    # Estratégia alternativa: normaliza para caixa baixa e usa conjunto por
    # compreensão, contando apenas os elementos únicos via len(set(...)).
    return len({ch for ch in string.lower()})
