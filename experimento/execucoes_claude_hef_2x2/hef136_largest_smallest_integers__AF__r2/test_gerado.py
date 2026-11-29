import pytest
from alvo import largest_smallest_integers


# R1 — Exemplos da docstring


def test_r1_exemplo_lista_com_positivos_retorna_none_e_menor_positivo():
    # Sem negativos: 'a' é None; 'b' é o menor positivo (1)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_lista_vazia_retorna_none_none():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_lista_com_apenas_zero_retorna_none_none():
    # Zero não é positivo nem negativo
    assert largest_smallest_integers([0]) == (None, None)


# R1 — Maior negativo e menor positivo


def test_r1_retorna_maior_negativo_e_menor_positivo():
    # Negativos: -5, -2, -9 -> maior é -2 (mais próximo de zero)
    # Positivos: 4, 1, 7 -> menor é 1
    assert largest_smallest_integers([-5, 4, -2, 1, -9, 7]) == (-2, 1)


def test_r1_apenas_negativos_retorna_maior_negativo_e_none():
    assert largest_smallest_integers([-3, -8, -1, -6]) == (-1, None)


def test_r1_apenas_um_negativo_e_um_positivo():
    assert largest_smallest_integers([-4, 9]) == (-4, 9)


# R1 — Fronteiras com zero


def test_r1_zero_nao_conta_como_negativo_nem_positivo():
    # Zero é ignorado; apenas -1 e 1 são considerados
    assert largest_smallest_integers([0, -1, 0, 1, 0]) == (-1, 1)


def test_r1_zero_com_apenas_negativos_nao_altera_resultado():
    assert largest_smallest_integers([-2, 0, -7]) == (-2, None)


def test_r1_zero_com_apenas_positivos_nao_altera_resultado():
    assert largest_smallest_integers([0, 5, 0, 3]) == (None, 3)


# R1 — Fronteiras com ±1 (menor módulo não nulo)


def test_r1_fronteira_menos_um_e_um():
    assert largest_smallest_integers([-1, 1]) == (-1, 1)


def test_r1_menor_positivo_pode_estar_em_qualquer_posicao():
    assert largest_smallest_integers([10, 20, 1, 30]) == (None, 1)


def test_r1_maior_negativo_pode_estar_em_qualquer_posicao():
    assert largest_smallest_integers([-10, -1, -20]) == (-1, None)


# R1 — Duplicatas


def test_r1_valores_repetidos_nao_alteram_resultado():
    assert largest_smallest_integers([-2, -2, 3, 3, -2, 3]) == (-2, 3)


# R1 — Ausência de positivos/negativos com entradas mistas de zero


def test_r1_somente_zeros_repetidos_retorna_none_none():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)
