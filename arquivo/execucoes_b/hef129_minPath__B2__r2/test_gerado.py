"""Testes gerados pela condição B2 (agente v2) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grade 3x3 sequencial, k=3, caminho mínimo [1,2,1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: k=1 retorna o menor valor da grade
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/normal] Grade 2x2 com k=1 retorna o valor 1
    assert minPath([[1, 2], [3, 4]], 1) == [1]


def test_c4_r1():
    # [R1/normal] Grade 2x2 com k=2: o menor caminho parte de 1 e vai ao vizinho de menor valor (2)
    assert minPath([[1, 2], [3, 4]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Grade 2x2 com k=3: caminho lexicograficamente mínimo [1,2,1] (pode revisitar células)
    assert minPath([[1, 2], [3, 4]], 3) == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grade 2x2 com k=4 em que o caminho mínimo alterna 1 e 2
    assert minPath([[1, 2], [3, 4]], 4) == [1, 2, 1, 2]


def test_c7_r1():
    # [R1/normal] Grade 3x3 com k=1 onde o mínimo 1 está no centro
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 1) == [1]


def test_c8_r1():
    # [R1/normal] Grade 3x3 com k=2: a partir de 1 (centro) o vizinho de menor valor é 2
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 2) == [1, 2]


def test_c9_r1():
    # [R1/normal] Grade 3x3 com k=4 seguindo o caminho de menores valores vizinhos a partir de 1
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 4) == [1, 2, 1, 2]


def test_c10_r1():
    # [R1/normal] Grade 3x3 com permutação embaralhada e k=3, verificando escolha lexicográfica entre vizinhos
    assert minPath([[2, 7, 4], [8, 5, 6], [3, 9, 1]], 3) == [1, 3, 2]


def test_c11_r1():
    # [R1/normal] Grade 4x4 sequencial com k=2: caminho inicia em 1 e vai ao menor vizinho
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 2) == [1, 2]


def test_c12_r1():
    # [R1/normal] Grade 4x4 com k=5 seguindo alternância 1-2 pela aresta
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 5) == [1, 2, 1, 2, 1]


def test_c13_r1():
    # [R1/normal] Grade 2x2 com valores em ordem invertida e k=2
    assert minPath([[4, 3], [2, 1]], 2) == [1, 2]


def test_c14_r1():
    # [R1/normal] Grade 3x3 com 1 no canto e k=3: menor caminho a partir do canto
    assert minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 3) == [1, 9, 1]


def test_c15_r1():
    # [R1/fronteira] Limite inferior de N: grade 2x2 (N=2 mínimo) com k=1
    assert minPath([[2, 4], [1, 3]], 1) == [1]


def test_c16_r1():
    # [R1/fronteira] Limite inferior de k: k=1 retorna exatamente uma célula (lista de tamanho 1)
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1) == [1]


def test_c17_r1():
    # [R1/fronteira] k igual ao número de células (k=N*N=9) em grade 3x3 com valores sequenciais: tamanho do retorno é 9
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 9) == [1, 2, 1, 2, 1, 2, 1, 2, 1]


def test_c18_r1():
    # [R1/fronteira] k maior que N*N (k=10) em grade 3x3: o caminho ainda tem k células (podem repetir)
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 10) == [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]


def test_c19_r1():
    # [R1/fronteira] Limite de cobertura: grade 2x2 com k=6 (k > N*N) mantém tamanho k
    assert minPath([[1, 2], [3, 4]], 6) == [1, 2, 1, 2, 1, 2]


def test_c20_r1():
    # [R1/normal] Grade 3x3 com k=6 cujo caminho mínimo cobre padrão 1-2-1-2-1-2 pela aresta 1-2
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 6) == [1, 2, 1, 2, 1, 2]


def test_c21_r1():
    # [R1/normal] Grade 2x2 com k=5: padrão alternado 1-2 de comprimento 5
    assert minPath([[1, 2], [3, 4]], 5) == [1, 2, 1, 2, 1]


def test_c22_r1():
    # [R1/invalida] Entrada inválida: k zero viola 'k' inteiro positivo
    with pytest.raises(ValueError):
        minPath([[1, 2], [3, 4]], 0)


def test_c23_r1():
    # [R1/invalida] Entrada inválida: k negativo viola 'k' inteiro positivo
    with pytest.raises(ValueError):
        minPath([[1, 2], [3, 4]], -1)
