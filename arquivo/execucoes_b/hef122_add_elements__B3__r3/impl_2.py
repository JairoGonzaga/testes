def add_elements(arr, k):
    # Estratégia alternativa: usar a própria string de cada elemento para
    # contar dígitos, filtrando e somando via redução funcional.
    def has_at_most_two_digits(n):
        # Considera o valor absoluto para não contar o sinal de negativos.
        return len(str(abs(n))) <= 2

    return sum(
        filter(has_at_most_two_digits, arr[:k])
    )
