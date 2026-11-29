def string_sequence(n: int) -> str:
    # Estratégia alternativa: construir a sequência via join sobre um range
    # gerado a partir de uma lista de caracteres de dígitos decimais,
    # em vez de convertendo cada inteiro com str() dentro de um laço.
    # Para n >= 0, range(n + 1) cobre 0..n inclusive; para n = 0 resulta em '0'.
    return " ".join(map(str, range(n + 1)))
