def add_elements(arr, k):
    # Estratégia alternativa: transformar a condição "no máximo dois dígitos"
    # em uma checagem de intervalo sobre o valor absoluto, e somar via redução.
    def has_at_most_two_digits(x):
        return -99 <= x <= 99

    prefix = arr[:k]
    return sum(filter(has_at_most_two_digits, prefix))
