def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions."""
    indices_pares = range(0, len(lst), 2)
    valores_em_posicoes_pares = (lst[i] for i in indices_pares)
    return sum(filter(lambda v: v % 2 != 0, valores_em_posicoes_pares))
