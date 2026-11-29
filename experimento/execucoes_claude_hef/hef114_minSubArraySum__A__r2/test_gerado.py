import pytest

from alvo import minSubArraySum


# R1 — Encontrar a soma mínima de qualquer sub-array não vazio.

def test_r1_exemplo_docstring_misto():
    # Exemplo da docstring: [2, 3, 4, 1, 2, 4] -> 1 (sub-array [1])
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    # Exemplo da docstring: [-1, -2, -3] -> -6 (sub-array completo)
    assert minSubArraySum([-1, -2, -3]) == -6


def test_r1_elemento_unico_positivo():
    # Único elemento: o menor sub-array não vazio é o próprio elemento
    assert minSubArraySum([5]) == 5


def test_r1_elemento_unico_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_elemento_unico_zero():
    assert minSubArraySum([0]) == 0


def test_r1_sub_array_negativo_no_meio():
    # Sub-array de soma mínima está no meio: [-5, -1] -> -6 (ou [-5] -> -5, -6 é menor)
    assert minSubArraySum([3, -5, -1, 4]) == -6


def test_r1_sub_array_minimo_nao_e_o_menor_elemento():
    # O menor elemento isolado é -4, mas [1, -3, -2] soma -4 e [-4, 1] soma -3;
    # o mínimo global é obtido por [-4] = -4 ou [1, -3, -2] = -4 -> -4
    assert minSubArraySum([1, -3, -2, 5]) == -4


def test_r1_todos_positivos_retorna_menor_elemento():
    # Com todos positivos, o sub-array de soma mínima é um único elemento
    assert minSubArraySum([10, 2, 8, 3]) == 2


def test_r1_soma_zero_entre_positivos_e_negativos():
    # Sub-array [-2, 2] soma 0 e não é mínimo; o mínimo é [-2] = -2
    assert minSubArraySum([4, -2, 2, 6]) == -2


def test_r1_valores_com_zeros():
    assert minSubArraySum([0, 0, -1, 0]) == -1


def test_r1_negativo_grande_isolado():
    assert minSubArraySum([100, -1000, 50]) == -1000


def test_r1_todos_iguais_negativos():
    # [-3, -3, -3]: menor soma é o array inteiro = -9
    assert minSubArraySum([-3, -3, -3]) == -9


def test_r1_resultado_e_inteiro():
    assert isinstance(minSubArraySum([2, 3, 4, 1, 2, 4]), int)


def test_r1_ordem_nao_altera_resultado_de_soma_minima():
    # Mesmos elementos em outra ordem, mesmo mínimo
    assert minSubArraySum([1, 2, 4, 2, 3, 4]) == minSubArraySum([2, 3, 4, 1, 2, 4])


def test_r1_grandes_valores_inteiros():
    big = 10**12
    assert minSubArraySum([big, -big, big]) == -big
