from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Exemplos resolvidos à mão:
    # 1) [1.0, 2.0, 3.0, 4.0, 5.0, 2.2]
    #    Ordenado: [1.0, 2.0, 2.2, 3.0, 4.0, 5.0]
    #    Diferenças adjacentes: 1.0, 0.2, 0.8, 1.0, 1.0 -> menor é 0.2 entre (2.0, 2.2)
    #    Resultado: (2.0, 2.2)
    # 2) [1.0, 2.0, 3.0, 4.0, 5.0, 2.0]
    #    Ordenado: [1.0, 2.0, 2.0, 3.0, 4.0, 5.0]
    #    Diferenças adjacentes: 1.0, 0.0, 1.0, 1.0, 1.0 -> menor é 0.0 entre (2.0, 2.0)
    #    Resultado: (2.0, 2.0)
    # 3) [3.0, 1.0]
    #    Ordenado: [1.0, 3.0]; diferença 2.0 -> Resultado: (1.0, 3.0)
    #
    # Ao ordenar, o par mais próximo é sempre formado por vizinhos adjacentes.
    # Para empates, mantém-se o primeiro par encontrado na ordem crescente.

    ordered = sorted(numbers)
    best_pair = (ordered[0], ordered[1])
    best_diff = ordered[1] - ordered[0]
    for i in range(1, len(ordered) - 1):
        diff = ordered[i + 1] - ordered[i]
        if diff < best_diff:
            best_diff = diff
            best_pair = (ordered[i], ordered[i + 1])
    return best_pair
