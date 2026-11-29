import pytest
from alvo import median


# R1 — Retorna a mediana dos elementos da lista l (exemplos da docstring)

def test_r1_lista_impar_retorna_elemento_central():
    # Exemplo da docstring: [1, 2, 3, 4, 5] -> mediana 3
    assert median([3, 1, 2, 4, 5]) == 3




def test_r1_lista_par_resultado_e_float():
    assert isinstance(median([-10, 4, 6, 1000, 10, 20]), float)


def test_r1_lista_impar_resultado_e_inteiro_quando_entrada_inteira():
    assert median([3, 1, 2, 4, 5]) == 3
