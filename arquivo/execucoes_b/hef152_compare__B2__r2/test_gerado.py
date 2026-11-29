"""Testes gerados pela condição B2 (agente v2) para hef152_compare."""

import math

import pytest

from alvo import compare


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: palpites todos corretos exceto dois, diferenças absolutas
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: várias diferenças não nulas, incluindo palpite negativo
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_c3_r1():
    # [R1/normal] Todos os palpites corretos devem resultar em lista só de zeros
    assert compare([7, 8, 9], [7, 8, 9]) == [0, 0, 0]


def test_c4_r1():
    # [R1/normal] Nenhum palpite correto: cada valor é o módulo da diferença
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_c5_r1():
    # [R1/normal] Palpite maior que o resultado: a diferença é positiva (valor absoluto)
    assert compare([2], [10]) == [8]


def test_c6_r1():
    # [R1/normal] Palpite menor que o resultado: a diferença absoluta é positiva
    assert compare([10], [2]) == [8]


def test_c7_r1():
    # [R1/normal] Diferença envolvendo valores negativos nos resultados e palpites
    assert compare([-5, -3], [-1, -4]) == [4, 1]


def test_c8_r1():
    # [R1/normal] Resultado zero com palpite positivo gera a própria magnitude do palpite
    assert compare([0, 0], [5, 0]) == [5, 0]


def test_c9_r1():
    # [R1/normal] Palpite zero com resultado positivo gera o próprio resultado como diferença
    assert compare([6, 0], [0, 3]) == [6, 3]


def test_c10_r1():
    # [R1/normal] Diferenças de sinais opostos (score positivo, guess negativo) somam magnitudes
    assert compare([3], [-3]) == [6]


def test_c11_r1():
    # [R1/normal] Lista com um único jogo correto retorna lista com um zero
    assert compare([42], [42]) == [0]


def test_c12_r1():
    # [R1/normal] Lista com um único jogo incorreto retorna a diferença absoluta
    assert compare([1], [4]) == [3]


def test_c13_r1():
    # [R1/normal] Listas vazias devem retornar lista vazia de mesmo tamanho (zero)
    assert compare([], []) == []


def test_c14_r1():
    # [R1/fronteira] Diferença de exatamente 1 entre score e guess deve ser 1, não 0
    assert compare([5], [6]) == [1]


def test_c15_r1():
    # [R1/fronteira] Valores iguais a zero em ambos os lados resultam em acerto (0)
    assert compare([0], [0]) == [0]


def test_c16_r1():
    # [R1/fronteira] Diferença entre o maior e o menor possível dentro de inteiros pequenos
    assert compare([100], [-100]) == [200]


def test_c17_r1():
    # [R1/normal] Mistura de acertos e erros em posições variadas preserva a ordem dos índices
    assert compare([9, 1, 4, 4, 0], [9, 3, 4, 1, 0]) == [0, 2, 0, 3, 0]


def test_c18_r1():
    # [R1/normal] Diferenças grandes com números de magnitude elevada
    assert compare([1000000], [-1000000]) == [2000000]


def test_c19_r1():
    # [R1/normal] Resultado e palpite iguais e negativos resultam em acerto
    assert compare([-7, -7], [-7, -7]) == [0, 0]


def test_c20_r1():
    # [R1/normal] Lista longa com padrão de diferenças crescentes
    assert compare([0, 0, 0, 0, 0], [0, 1, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_c21_r1():
    # [R1/invalida] Listas de tamanhos diferentes violam a premissa de comprimento igual entre scores e guesses
    with pytest.raises(ValueError):
        compare([1, 2, 3], [1, 2])


def test_c22_r1():
    # [R1/invalida] Lista de palpites vazia contra lista de resultados não vazia viola a igualdade de tamanhos
    with pytest.raises(ValueError):
        compare([1], [])
