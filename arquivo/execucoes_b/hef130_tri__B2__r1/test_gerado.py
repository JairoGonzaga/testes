"""Testes gerados pela condição B2 (agente v2) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: tri(3) deve devolver [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_c2_r1():
    # [R1/fronteira] n = 0: a lista deve conter apenas os primeiros n+1 = 1 termo, que é tri(0) = 1 (n par: 1 + 0/2)
    assert tri(0) == [1]


def test_c3_r1():
    # [R1/fronteira] n = 1: primeiros 2 termos, tri(0)=1 e tri(1)=3 (caso base)
    assert tri(1) == [1, 3]


def test_c4_r1():
    # [R1/normal] n = 2: tri(2) = 1 + 2/2 = 2 (termo par)
    assert tri(2) == [1, 3, 2]


def test_c5_r1():
    # [R1/normal] n = 4: tri(4) = 1 + 4/2 = 3, e tri(3) = 8 conforme exemplo
    assert tri(4) == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n = 5: tri(5) = tri(4) + tri(3) + tri(6), com tri(6) = 1 + 6/2 = 4; logo tri(5) = 3 + 8 + 4 = 15
    assert tri(5) == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n = 6: termo par tri(6) = 1 + 6/2 = 4, após a sequência de n = 5
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] Verifica que o primeiro termo é 3 para n >= 1 (tri(1) = 3) e que o tamanho da lista é n+1 para n = 10
    assert tri(10) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c9_r1():
    # [R1/normal] Os termos pares seguem 1 + n/2: para n = 8 deve-se ter tri(8) = 5, último elemento da lista de tamanho 9
    assert tri(8) == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c10_r1():
    # [R1/normal] n = 7: tri(7) = tri(6) + tri(5) + tri(8) = 4 + 15 + 5 = 24
    assert tri(7) == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c11_r1():
    # [R1/normal] n = 3 com a lista devolvida tendo exatamente n+1 = 4 elementos, verificado pelo valor completo da lista
    assert tri(3) == [1, 3, 2, 8]


def test_c12_r1():
    # [R1/invalida] n negativo não é entrada válida (a especificação exige inteiro não negativo)
    with pytest.raises(ValueError):
        tri(-1)


def test_c13_r1():
    # [R1/invalida] n não inteiro (float) não é entrada válida
    with pytest.raises(TypeError):
        tri(2.5)


def test_c14_r1():
    # [R1/invalida] n do tipo string não é entrada válida
    with pytest.raises(TypeError):
        tri('3')


def test_c15_r1():
    # [R1/invalida] n = None não é entrada válida
    with pytest.raises(TypeError):
        tri(None)


def test_c16_r1():
    # [R1/fronteira] Fronteira logo abaixo de zero: n = -1 já é inválido, testado acima; aqui confirma-se que n = 0 é aceito e não lança exceção
    assert tri(0) == [1]


def test_c17_r1():
    # [R1/normal] Tipo de retorno: a função devolve uma lista (não tupla) de inteiros/valores numéricos
    assert tri(3) == [1, 3, 2, 8]


def test_c18_r1():
    # [R1/normal] n = 9: tri(9) = tri(8) + tri(7) + tri(10), com tri(10) = 1 + 10/2 = 6; logo tri(9) = 5 + 24 + 6 = 35
    assert tri(9) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c19_r1():
    # [R1/normal] n = 10: último termo par tri(10) = 1 + 10/2 = 6
    assert tri(10) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c20_r1():
    # [R1/invalida] n booleano não deve ser tratado como inteiro válido (True é int em Python, mas o domínio pede inteiro não negativo; caso de tipo inválido)
    with pytest.raises(TypeError):
        tri(True)
