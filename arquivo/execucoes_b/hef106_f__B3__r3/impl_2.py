def f(n):
    # Estratégia alternativa: acumulação incremental, sem chamar funções auxiliares
    # de fatorial/soma. Mantém dois acumuladores ao longo de i = 1..n:
    #   fact = i! (atualizado multiplicando por i)
    #   total = 1 + 2 + ... + i (atualizado somando i)
    # Para i par usa fact; para i ímpar usa total.
    result = []
    fact = 1
    total = 0
    for i in range(1, n + 1):
        fact *= i
        total += i
        result.append(fact if i % 2 == 0 else total)
    return result
