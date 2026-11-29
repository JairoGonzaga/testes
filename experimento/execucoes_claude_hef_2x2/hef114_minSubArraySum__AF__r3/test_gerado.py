import pytest

from alvo import minSubArraySum


# R1 — Retorna a menor soma de qualquer sub-array não vazio de nums.

def test_r1_exemplo_docstring_positivos_e_mistos():
    # Exemplo da docstring: o menor sub-array é [1]
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    # Exemplo da docstring: o sub-array com todos os elementos é a menor soma
    assert minSubArraySum([-1, -2, -3]) == -6


def test_r1_elemento_unico_positivo():
    # Sub-array não vazio de um único elemento
    assert minSubArraySum([5]) == 5


def test_r1_elemento_unico_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_elemento_unico_zero():
    assert minSubArraySum([0]) == 0


def test_r1_menor_soma_e_sub_array_intermediario():
    # O mínimo está no meio: [-5, -1] soma -6, sub-array de 2 elementos
    assert minSubArraySum([3, -5, -1, 4]) == -6


def test_r1_menor_soma_e_sub_array_de_um_elemento_negativo():
    # Mínimo é o próprio elemento negativo isolado
    assert minSubArraySum([4, -10, 3]) == -10


def test_r1_sub_array_negativo_contiguo_supera_elemento_isolado():
    # [-2, -3] = -5 é menor que qualquer elemento isolado (-2, -3)?
    # Aqui o menor é -5 (sub-array), não -3 (elemento isolado)
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_r1_todos_positivos_retorna_menor_elemento():
    # Com todos positivos, o menor sub-array é o menor elemento
    assert minSubArraySum([7, 2, 9, 4]) == 2


def test_r1_todos_iguais_negativos():
    assert minSubArraySum([-2, -2, -2]) == -6


def test_r1_zeros_e_positivos():
    assert minSubArraySum([0, 0, 3]) == 0


def test_r1_zeros_e_negativos():
    assert minSubArraySum([0, -1, 0]) == -1


def test_r1_mistura_com_zero_no_meio():
    assert minSubArraySum([4, 0, -3, 2]) == -3


def test_r1_sub_array_negativo_no_final():
    assert minSubArraySum([5, 6, -8, -4]) == -12


def test_r1_sub_array_negativo_no_inicio():
    assert minSubArraySum([-9, -1, 5, 6]) == -10


def test_r1_valores_grandes():
    assert minSubArraySum([10**9, -10**9, 10**9]) == -10**9


def test_r1_sub_array_longo_com_soma_minima():
    # Mínimo é a soma de todo o array negativo
    assert minSubArraySum([-1] * 100) == -100
