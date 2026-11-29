import pytest
from alvo import sort_array


# R1 — Ordenação por quantidade de bits 1 na representação binária (crescente);
#      em caso de empate, ordenação pelo valor decimal (crescente).

def test_r1_exemplo_docstring_ordenacao_basica():
    # Exemplo da docstring: 1(1 bit), 2(1), 4(1), 3(2), 5(2)
    # Empates em 1 bit: 1, 2, 4 -> ordem decimal; 2 bits: 3, 5 -> ordem decimal.
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 4, 3, 5]


def test_r1_exemplo_docstring_com_zero():
    # 0 tem zero bits 1, deve vir primeiro.
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 4, 3]


def test_r1_ordenacao_por_contagem_de_uns_antes_do_valor():
    # 7 (111, três bits 1) deve vir depois de 8 (1000, um bit 1) mesmo sendo menor que 8? Não: 7 > 8 em valor,
    # mas 8 tem menos bits 1, então 8 vem antes de 7.
    assert sort_array([7, 8]) == [8, 7]


def test_r1_desempate_pelo_valor_decimal_quando_mesma_quantidade_de_uns():
    # 3 (11), 5 (101), 6 (110): todos têm dois bits 1 -> ordem decimal.
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_elemento_unico():
    assert sort_array([42]) == [42]


def test_r1_todos_iguais():
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_r1_apenas_zeros():
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_valores_limite_zero_e_um():
    # 0 tem 0 bits 1; 1 tem 1 bit 1.
    assert sort_array([1, 0]) == [0, 1]


def test_r1_potencias_de_dois_todas_com_um_bit():
    # Todas têm exatamente um bit 1 -> ordem decimal.
    assert sort_array([16, 1, 8, 2, 4]) == [1, 2, 4, 8, 16]


def test_r1_numero_com_muitos_bits_um_depois_de_numero_com_menos_uns():
    # 255 (11111111, oito bits 1) deve vir por último entre {255, 128, 3}.
    # 128 (1 bit), 3 (2 bits), 255 (8 bits).
    assert sort_array([255, 3, 128]) == [128, 3, 255]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    a = sort_array([1, 5, 2, 3, 4])
    b = sort_array([4, 3, 2, 5, 1])
    assert a == b == [1, 2, 4, 3, 5]
