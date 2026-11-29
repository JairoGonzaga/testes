import pytest
from alvo import minSubArraySum


# R1 — Retorna a soma mínima de qualquer sub-array não vazio de nums.

def test_r1_exemplo_da_docstring_com_positivos():
    # Exemplo explícito da especificação
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_da_docstring_todos_negativos():
    # Exemplo explícito da especificação
    assert minSubArraySum([-1, -2, -3]) == -6


def test_r1_elemento_unico_positivo():
    # Sub-array não vazio de um único elemento é a própria soma
    assert minSubArraySum([5]) == 5


def test_r1_elemento_unico_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_elemento_unico_zero():
    assert minSubArraySum([0]) == 0


def test_r1_todos_positivos_retorna_menor_elemento():
    # Com todos positivos, o menor sub-array não vazio é o menor elemento
    assert minSubArraySum([4, 2, 9, 3]) == 2


def test_r1_sub_array_negativo_no_meio():
    # Sub-array [-5] (ou [-4, -1]) produz o mínimo
    assert minSubArraySum([3, -5, 2, 1]) == -5


def test_r1_sub_array_contiguo_de_soma_minima():
    # O mínimo é a soma do trecho [-3, -4] = -7
    assert minSubArraySum([1, -3, -4, 2]) == -7


def test_r1_soma_de_varios_elementos_negativos_supera_um_elemento():
    # [-1, -2] = -3 é menor que [-1] = -1 e que [-2] = -2
    assert minSubArraySum([-1, -2]) == -3


def test_r1_com_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_zeros_e_negativos():
    assert minSubArraySum([0, -2, 0, -1]) == -3


def test_r1_valores_grandes():
    assert minSubArraySum([10**9, -10**9, 10**9]) == -10**9


def test_r1_mistura_que_exige_sub_array_de_tamanho_maior_que_um():
    # Melhor sub-array é [-2, -3, 1] não; [-2, -3] = -5 é o mínimo
    assert minSubArraySum([4, -2, -3, 1]) == -5
