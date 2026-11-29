"""Testes gerados pela condição B2 (agente v2) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: tri(3) deve devolver [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_c2_r1():
    # [R1/fronteira] n = 0 devolve a lista com apenas o primeiro termo tri(0) = 1 (n + 1 = 1 elemento)
    assert tri(0) == [1]


def test_c3_r1():
    # [R1/fronteira] n = 1 devolve os termos tri(0) e tri(1): [1, 3]
    assert tri(1) == [1, 3]


def test_c4_r1():
    # [R1/normal] n = 2: tri(2) = 1 + 2/2 = 2, lista [1, 3, 2]
    assert tri(2) == [1, 3, 2]


def test_c5_r1():
    # [R1/normal] n = 4: tri(4) = 1 + 4/2 = 3, lista [1, 3, 2, 8, 3]
    assert tri(4) == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n = 5: tri(5) = tri(4) + tri(3) + tri(6), com tri(6) = 1 + 6/2 = 4; tri(5) = 3 + 8 + 4 = 15
    assert tri(5) == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n = 6: tri(6) = 1 + 6/2 = 4, lista de 7 elementos ao acrescentar 4 aos termos anteriores
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] n = 7: tri(7) = tri(6) + tri(5) + tri(8), com tri(8) = 1 + 8/2 = 5; tri(7) = 4 + 15 + 5 = 24
    assert tri(7) == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c9_r1():
    # [R1/normal] Verifica que o tamanho da lista é n + 1 para n pequeno (n = 10 gera 11 elementos)
    assert tri(10) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c10_r1():
    # [R1/normal] Termos de índice par seguem tri(n) = 1 + n/2 (exemplo para n = 8 com valor 5 na posição 8)
    assert tri(8) == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c11_r1():
    # [R1/normal] Saída para n = 9, com tri(9) calculado pela recorrência ímpar: tri(8)+tri(7)+tri(10) = 5 + 24 + 6 = 35
    assert tri(9) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c12_r1():
    # [R1/invalida] Entrada negativa está fora do domínio (n deve ser não negativo); a função deve rejeitá-la com exceção
    with pytest.raises(ValueError):
        tri(-1)


def test_c13_r1():
    # [R1/invalida] Entrada negativa maior em módulo também deve ser rejeitada
    with pytest.raises(ValueError):
        tri(-5)


def test_c14_r1():
    # [R1/invalida] Entrada não inteira (float) não é um inteiro não negativo
    with pytest.raises(TypeError):
        tri(2.5)


def test_c15_r1():
    # [R1/invalida] Entrada do tipo string não é inteiro não negativo
    with pytest.raises(TypeError):
        tri('3')


def test_c16_r1():
    # [R1/normal] n = 3 com argumento passado como keyword
    assert tri(n=3) == [1, 3, 2, 8]


def test_c17_r1():
    # [R1/normal] Lista retornada para n = 1 deve ser exatamente [1, 3] com o primeiro termo tri(0) = 1 e tri(1) = 3
    assert tri(1) == [1, 3]


def test_c18_r1():
    # [R1/normal] n = 12, verificando o termo par tri(12) = 1 + 12/2 = 7 no fim da lista
    assert tri(12) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7]


def test_c19_r1():
    # [R1/normal] Primeiro termo ímpar após tri(1) é tri(3) = 8; garante a recorrência ímpar em n = 3
    assert tri(3) == [1, 3, 2, 8]


def test_c20_r1():
    # [R1/invalida] None não é um inteiro não negativo válido
    with pytest.raises(TypeError):
        tri(None)


def test_c21_r1():
    # [R1/invalida] Booleano não deve ser aceito como inteiro não negativo na especificação
    with pytest.raises(TypeError):
        tri(True)


def test_c22_r1():
    # [R1/normal] n = 11, termos ímpares recursivos: tri(11) = tri(10) + tri(9) + tri(12) = 6 + 35 + 7 = 48
    assert tri(11) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48]
