import pytest
from alvo import largest_smallest_integers


# R1 - Exemplos da docstring

def test_r1_exemplo_lista_com_positivos_retorna_none_e_menor_positivo():
    # Sem negativos: 'a' é None; 'b' é o menor positivo (1)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_lista_vazia_retorna_none_none():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_lista_com_apenas_zero_retorna_none_none():
    # Zero não é positivo nem negativo
    assert largest_smallest_integers([0]) == (None, None)


# R1 - 'a' é o maior dos negativos

def test_r1_maior_negativo_e_o_mais_proximo_de_zero():
    # Entre -7, -3 e -10, o "maior" negativo é -3
    assert largest_smallest_integers([-7, -3, -10]) == (-3, None)


def test_r1_negativos_e_positivos_retorna_maior_negativo_e_menor_positivo():
    assert largest_smallest_integers([-2, 5, -8, 3, 9, -1]) == (-1, 3)


def test_r1_apenas_um_negativo_retorna_ele_como_a():
    assert largest_smallest_integers([-4]) == (-4, None)


# R1 - 'b' é o menor dos positivos

def test_r1_menor_positivo_entre_varios():
    assert largest_smallest_integers([10, 2, 7, 15]) == (None, 2)


def test_r1_apenas_um_positivo_retorna_ele_como_b():
    assert largest_smallest_integers([6]) == (None, 6)


# R1 - Valores-limite: zero é ignorado

def test_r1_zero_nao_e_considerado_positivo_nem_negativo():
    # Zero não pode virar 'b' nem 'a'
    assert largest_smallest_integers([0, 4, 0, -2]) == (-2, 4)


def test_r1_zero_com_somente_positivos_nao_altera_b():
    assert largest_smallest_integers([0, 5, 0]) == (None, 5)


def test_r1_zero_com_somente_negativos_nao_altera_a():
    assert largest_smallest_integers([0, -5, 0]) == (-5, None)


# R1 - Valores-limite: menor inteiro positivo é 1 e maior negativo é -1

def test_r1_limite_menor_positivo_um():
    assert largest_smallest_integers([3, 1, 2]) == (None, 1)


def test_r1_limite_maior_negativo_menos_um():
    assert largest_smallest_integers([-3, -1, -2]) == (-1, None)


# R1 - Valores-limite: ordem dos elementos não altera o resultado

def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert largest_smallest_integers([7, -1, 3, -9, 1]) == (-1, 1)
    assert largest_smallest_integers([1, 3, -9, 7, -1]) == (-1, 1)


# R1 - Valores-limite: duplicatas

def test_r1_duplicatas_nao_alteram_extremos():
    assert largest_smallest_integers([2, 2, -4, -4, 2]) == (-4, 2)


# R1 - Valores-limite: lista apenas com negativos e apenas com positivos

def test_r1_somente_negativos_b_é_none():
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_somente_positivos_a_é_none():
    assert largest_smallest_integers([5, 2, 9]) == (None, 2)
