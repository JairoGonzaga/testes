"""Testes gerados pela condição B2 (agente v2) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última letra isolada como palavra após espaço (exemplo 'apple pi e') deve retornar True
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] Última letra faz parte de uma palavra ('apple pie', exemplo) deve retornar False
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/normal] Espaço após a letra final ('apple pi e ', exemplo) torna o último caractere não-letra: False
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/normal] String vazia retorna False (exemplo)
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/normal] Única letra isolada, sem espaço, forma uma palavra de um caractere: 'a' é a última letra e não faz parte de palavra maior, deve ser True
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/normal] Letra isolada após espaço no início da string: ' b' deve ser True
    assert check_if_last_char_is_a_letter(' b') == True


def test_c7_r1():
    # [R1/normal] Palavra de uma única letra precedida de espaço e outras palavras, com maiúscula: 'hello Z' deve ser True
    assert check_if_last_char_is_a_letter('hello Z') == True


def test_c8_r1():
    # [R1/normal] Última letra termina palavra longa 'banana' sem espaço antes: False
    assert check_if_last_char_is_a_letter('banana') == False


def test_c9_r1():
    # [R1/normal] Última palavra de múltiplas letras ('pi e' seguido de 'xyz' sem espaço final): palavra 'xyz' inteira, último caractere faz parte de palavra: False
    assert check_if_last_char_is_a_letter('apple pi xyz') == False


def test_c10_r1():
    # [R1/normal] Último caractere é dígito, não letra alfabética: False
    assert check_if_last_char_is_a_letter('apple pi 5') == False


def test_c11_r1():
    # [R1/normal] Último caractere é pontuação após letra isolada: False
    assert check_if_last_char_is_a_letter('apple pi e.') == False


def test_c12_r1():
    # [R1/normal] Último caractere é espaço isolado (string só de espaço): False
    assert check_if_last_char_is_a_letter(' ') == False


def test_c13_r1():
    # [R1/fronteira] Duas letras separadas por espaço, a última isolada: True
    assert check_if_last_char_is_a_letter('a b') == True


def test_c14_r1():
    # [R1/fronteira] Duas letras juntas, sem espaço: a última faz parte da palavra 'ab': False
    assert check_if_last_char_is_a_letter('ab') == False


def test_c15_r1():
    # [R1/fronteira] Letra isolada seguida de dois espaços finais: último caractere é espaço: False
    assert check_if_last_char_is_a_letter('x y  ') == False


def test_c16_r1():
    # [R1/fronteira] Letra isolada seguida de quebra de linha (não é letra): False
    assert check_if_last_char_is_a_letter('x y\n') == False


def test_c17_r1():
    # [R1/fronteira] Letra maiúscula isolada no final: True
    assert check_if_last_char_is_a_letter('one Q') == True


def test_c18_r1():
    # [R1/fronteira] Letra isolada após espaço duplo entre palavras: True
    assert check_if_last_char_is_a_letter('one  k') == True


def test_c19_r1():
    # [R1/invalida] Entrada None não é string: deve levantar exceção
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(None)


def test_c20_r1():
    # [R1/invalida] Entrada numérica não é string: deve levantar exceção
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(123)


def test_c21_r1():
    # [R1/normal] Letra com acento isolada após espaço é caractere alfabético: True
    assert check_if_last_char_is_a_letter('ola é') == True
