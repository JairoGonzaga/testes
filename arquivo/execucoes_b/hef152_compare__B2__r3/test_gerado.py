"""Testes gerados pela condição B2 (agente v2) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: palpites todos corretos exceto dois, diferenças absolutas
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: diferenças absolutas com palpites negativos e zeros
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos retornam zeros
    assert compare([1, 2, 3], [1, 2, 3]) == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Nenhum palpite correto: retorna a diferença absoluta de cada posição
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_c5_r1():
    # [R1/normal] Palpite maior que o resultado: diferença é positiva (valor absoluto)
    assert compare([2], [9]) == [7]


def test_c6_r1():
    # [R1/normal] Palpite menor que o resultado: diferença é positiva (valor absoluto)
    assert compare([9], [2]) == [7]


def test_c7_r1():
    # [R1/normal] Palpite negativo contra resultado positivo
    assert compare([5], [-5]) == [10]


def test_c8_r1():
    # [R1/normal] Resultado negativo contra palpite negativo, diferença absoluta
    assert compare([-3], [-7]) == [4]


def test_c9_r1():
    # [R1/normal] Resultado zero com palpite zero é acerto (0)
    assert compare([0], [0]) == [0]


def test_c10_r1():
    # [R1/normal] Resultado zero com palpite diferente de zero
    assert compare([0], [4]) == [4]


def test_c11_r1():
    # [R1/normal] Mistura de acertos e erros em posições alternadas
    assert compare([10, 20, 30, 40], [10, 25, 30, 35]) == [0, 5, 0, 5]


def test_c12_r1():
    # [R1/normal] Diferença de um único ponto
    assert compare([100], [101]) == [1]


def test_c13_r1():
    # [R1/normal] Valores grandes: diferença absoluta correta
    assert compare([1000000], [-1000000]) == [2000000]


def test_c14_r1():
    # [R1/fronteira] Lista de tamanho 1 com acerto
    assert compare([7], [7]) == [0]


def test_c15_r1():
    # [R1/fronteira] Listas vazias produzem lista vazia
    assert compare([], []) == []


def test_c16_r1():
    # [R1/fronteira] Diferença de uma unidade para cada lado do acerto: palpite uma unidade acima resulta em 1
    assert compare([5], [6]) == [1]


def test_c17_r1():
    # [R1/fronteira] Diferença de uma unidade para baixo do acerto resulta em 1
    assert compare([5], [4]) == [1]


def test_c18_r1():
    # [R1/normal] Lista com muitos elementos mantém o mesmo comprimento e ordem
    assert compare([1, 2, 3, 4, 5, 6, 7, 8], [1, 0, 3, 0, 5, 0, 7, 0]) == [0, 2, 0, 4, 0, 6, 0, 8]


def test_c19_r1():
    # [R1/normal] Ordem preservada: primeiro acerto, segundo erro, terceiro acerto
    assert compare([3, 8, 1], [3, 2, 1]) == [0, 6, 0]


def test_c20_r1():
    # [R1/normal] Palpite e resultado com grandes negativos, diferença absoluta
    assert compare([-100, -50], [-90, -60]) == [10, 10]


def test_c21_r1():
    # [R1/invalida] Listas de tamanhos diferentes não são suportadas pela regra (comprimentos iguais)
    with pytest.raises(IndexError):
        compare([1, 2, 3], [1, 2])
