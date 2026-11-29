def f(n):
    # Estratégia diferente: acumula fatorial e soma incrementalmente
    # em um único laço, em vez de chamar funções auxiliares separadas.
    resultado = []
    fatorial = 1   # i! acumulado
    soma = 0       # 1 + 2 + ... + i acumulado
    for i in range(1, n + 1):
        fatorial *= i
        soma += i
        if i % 2 == 0:
            resultado.append(fatorial)
        else:
            resultado.append(soma)
    return resultado
