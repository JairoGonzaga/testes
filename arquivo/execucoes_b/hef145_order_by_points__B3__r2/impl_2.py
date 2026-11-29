def _digit_sum(n):
    # Soma dos dígitos do valor absoluto; o sinal não conta como dígito.
    return sum(int(d) for d in str(abs(n)))


def order_by_points(nums):
    # Pares (índice, soma_dos_dígitos) para cada elemento, sem alterar a lista original.
    indexed = [(i, _digit_sum(v)) for i, v in enumerate(nums)]
    # Ordena pela soma; em caso de empate, o índice original desempata (sort estável + chave explícita).
    indexed.sort(key=lambda pair: (pair[1], pair[0]))
    # Reconstrói a lista de inteiros na ordem resultante.
    return [nums[i] for i, _ in indexed]
