import pytest
from alvo import prod_signs


# R1 — Exemplos da docstring

def test_r1_exemplo_misto_com_sinal_negativo():
    # 1 + 2 + 2 + 4 = 9, sinal produto = (+)(+)(+)(-) = -1 -> -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_com_zero_retorna_zero():
    # Produto dos sinais inclui 0 -> resultado 0
    assert prod_signs([0, 1]) == 0


def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# R1 — Casos derivados da regra: soma das magnitudes * produto dos sinais

def test_r1_todos_positivos_produto_sinais_positivo():
    # Magnitudes 1+2+3 = 6, sinais (+1)(+1)(+1) = 1 -> 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_dois_negativos_produto_sinais_positivo():
    # Magnitudes 1+2 = 3, sinais (-1)(-1) = 1 -> 3
    assert prod_signs([-1, -2]) == 3


def test_r1_um_negativo_produto_sinais_negativo():
    # Magnitudes 1+2 = 3, sinais (-1)(+1) = -1 -> -3
    assert prod_signs([-1, 2]) == -3


def test_r1_tres_negativos_produto_sinais_negativo():
    # Magnitudes 1+2+3 = 6, sinais (-1)^3 = -1 -> -6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_unico_elemento_positivo():
    assert prod_signs([5]) == 5


def test_r1_unico_elemento_negativo():
    # Magnitude 5, sinal -1 -> -5
    assert prod_signs([-5]) == -5


def test_r1_unico_elemento_zero_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_no_meio_anula_resultado():
    # Qualquer zero na lista torna o produto dos sinais 0
    assert prod_signs([3, 0, -4]) == 0


def test_r1_varios_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_magnitudes_usam_valor_absoluto():
    # Soma das magnitudes ignora o sinal: |-10| + |10| = 20, sinais (-1)(+1) = -1 -> -20
    assert prod_signs([-10, 10]) == -20


def test_r1_mistura_de_sinais_com_magnitudes_maiores():
    # Magnitudes 7+3+5 = 15, sinais (+1)(-1)(-1) = 1 -> 15
    assert prod_signs([7, -3, -5]) == 15
