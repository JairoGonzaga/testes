"""Testes gerados pela condição B2 (agente v2) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com n ímpar: n=3 gera [3, 5, 7]
    assert make_a_pile(3) == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n=1 (menor inteiro positivo, ímpar): apenas um nível com 1 pedra
    assert make_a_pile(1) == [1]


def test_c3_r1():
    # [R1/normal] n=2 (par): primeiro nível 2, próximo número par é 4
    assert make_a_pile(2) == [2, 4]


def test_c4_r1():
    # [R1/normal] n=4 (par): sequência de pares a partir de 4
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_c5_r1():
    # [R1/normal] n=5 (ímpar): sequência de ímpares a partir de 5
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c6_r1():
    # [R1/normal] n=6 (par): sequência de pares a partir de 6
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c7_r1():
    # [R1/normal] n=7 (ímpar): sequência de ímpares a partir de 7
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_c8_r1():
    # [R1/normal] n=10 (par): tamanho da lista e valores de pares
    assert make_a_pile(10) == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_c9_r1():
    # [R1/normal] n=9 (ímpar): tamanho da lista e valores de ímpares
    assert make_a_pile(9) == [9, 11, 13, 15, 17, 19, 21, 23, 25]


def test_c10_r1():
    # [R1/normal] n=8 (par): verifica a lista completa de pares
    assert make_a_pile(8) == [8, 10, 12, 14, 16, 18, 20, 22]


def test_c11_r1():
    # [R1/normal] n=12 (par): tamanho da lista igual a n e progressão de pares
    assert make_a_pile(12) == [12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34]


def test_c12_r1():
    # [R1/normal] n=11 (ímpar): tamanho da lista igual a n e progressão de ímpares
    assert make_a_pile(11) == [11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]


def test_c13_r1():
    # [R1/normal] n=20 (par): verifica o último elemento (n + 2*(n-1))
    assert make_a_pile(20) == [20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58]


def test_c14_r1():
    # [R1/normal] n=15 (ímpar): verifica o último elemento (n + 2*(n-1))
    assert make_a_pile(15) == [15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43]


def test_c15_r1():
    # [R1/normal] Cada elemento da lista é o anterior somado a 2 (progressão de passo 2)
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c16_r1():
    # [R1/normal] n=100 (par, valor grande): tamanho da lista e primeiro/último elemento
    assert make_a_pile(100) == [100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140, 142, 144, 146, 148, 150, 152, 154, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176, 178, 180, 182, 184, 186, 188, 190, 192, 194, 196, 198, 200, 202, 204, 206, 208, 210, 212, 214, 216, 218, 220, 222, 224, 226, 228, 230, 232, 234, 236, 238, 240, 242, 244, 246, 248, 250, 252, 254, 256, 258, 260, 262, 264, 266, 268, 270, 272, 274, 276, 278, 280, 282, 284, 286, 288, 290, 292, 294, 296, 298]


def test_c17_r1():
    # [R1/normal] n=99 (ímpar, valor grande): primeiro e último elemento
    assert make_a_pile(99) == [99, 101, 103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 123, 125, 127, 129, 131, 133, 135, 137, 139, 141, 143, 145, 147, 149, 151, 153, 155, 157, 159, 161, 163, 165, 167, 169, 171, 173, 175, 177, 179, 181, 183, 185, 187, 189, 191, 193, 195, 197]


def test_c18_r1():
    # [R1/fronteira] Limite inferior: n=1 é o menor inteiro positivo aceito e produz lista de um único nível
    assert make_a_pile(1) == [1]


def test_c19_r1():
    # [R1/fronteira] Limite entre ímpar e par: n=2 (par logo após o ímpar 1)
    assert make_a_pile(2) == [2, 4]


def test_c20_r1():
    # [R1/invalida] Entrada zero não é inteiro positivo; a regra não define resultado para ela
    with pytest.raises(Exception):
        make_a_pile(0)
