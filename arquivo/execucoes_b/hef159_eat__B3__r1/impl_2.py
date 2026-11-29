def eat(number, need, remaining):
    # Estratégia alternativa: trabalhar com o "déficit" de cenouras em vez de
    # calcular diretamente o total comido. A quantidade efetivamente consumida
    # é o mínimo entre o que falta comer (need) e o que existe em estoque (remaining).
    consumed = min(need, remaining)
    total = number + consumed
    left = remaining - consumed
    return [total, left]
