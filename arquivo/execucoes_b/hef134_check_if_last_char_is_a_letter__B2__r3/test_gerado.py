"""Testes gerados pela condição B2 (agente v2) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] última letra isolada como palavra após espaço (exemplo 'apple pi e' -> True)
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] última letra faz parte de uma palavra (exemplo 'apple pie' -> False)
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/normal] espaço após a letra final, mesmo sendo letra isolada (exemplo 'apple pi e ' -> False)
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/fronteira] string vazia retorna False (exemplo '' -> False)
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/normal] única letra sem espaços: é uma palavra de um caractere, não é isolada por espaço? Pela regra, a letra forma a palavra 'a' sem espaço anterior, portanto é a única letra de uma palavra, e não deve ser T
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/normal] letra isolada única no início após um espaço inicial
    assert check_if_last_char_is_a_letter(' z') == True


def test_c7_r1():
    # [R1/normal] última letra colada a uma palavra com letras anteriores, sem espaço (ex: 'abc')
    assert check_if_last_char_is_a_letter('abc') == False


def test_c8_r1():
    # [R1/normal] última letra isolada entre várias palavras
    assert check_if_last_char_is_a_letter('hello world x') == True


def test_c9_r1():
    # [R1/normal] última letra colada a palavra maior com espaços antes
    assert check_if_last_char_is_a_letter('hello worldx') == False


def test_c10_r1():
    # [R1/normal] última caractere é dígito, não letra alfabética
    assert check_if_last_char_is_a_letter('apple pi 3') == False


def test_c11_r1():
    # [R1/normal] última caractere é símbolo de pontuação
    assert check_if_last_char_is_a_letter('apple pi e.') == False


def test_c12_r1():
    # [R1/normal] última caractere é espaço isolado (string só de espaço)
    assert check_if_last_char_is_a_letter(' ') == False


def test_c13_r1():
    # [R1/normal] letra maiúscula isolada no final
    assert check_if_last_char_is_a_letter('apple pi E') == True


def test_c14_r1():
    # [R1/normal] letra maiúscula colada a palavra
    assert check_if_last_char_is_a_letter('apple piE') == False


def test_c15_r1():
    # [R1/fronteira] apenas espaços múltiplos no final após letra isolada
    assert check_if_last_char_is_a_letter('apple pi e  ') == False


def test_c16_r1():
    # [R1/fronteira] caractere de tabulação após letra isolada não é letra final válida
    assert check_if_last_char_is_a_letter('apple pi e\t') == False


def test_c17_r1():
    # [R1/normal] letra com acento tratada como alfabética e isolada
    assert check_if_last_char_is_a_letter('apple pi é') == True


def test_c18_r1():
    # [R1/normal] letra final isolada após múltiplos espaços intermediários
    assert check_if_last_char_is_a_letter('one   two   c') == True


def test_c19_r1():
    # [R1/invalida] entrada não string (None) deve gerar exceção
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(None)


def test_c20_r1():
    # [R1/invalida] entrada não string (inteiro) deve gerar exceção
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(123)


def test_c21_r1():
    # [R1/normal] palavra de duas letras com última letra colada
    assert check_if_last_char_is_a_letter('ab') == False
