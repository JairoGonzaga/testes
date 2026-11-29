def strange_sort_list(lst):
    # Estratégia alternativa: em vez de ordenar a lista inteira e alternar
    # índices, consumimos uma deque ordenada pelas duas pontas, alternando
    # entre o menor (popleft) e o maior (pop) restante.
    from collections import deque

    if not lst:
        return []

    dq = deque(sorted(lst))
    result = []
    take_min = True
    while dq:
        if take_min:
            result.append(dq.popleft())
        else:
            result.append(dq.pop())
        take_min = not take_min
    return result
