"""Testes gerados pela condição B2 (agente v2) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última letra isolada como palavra após espaço (exemplo 'apple pi e') deve retornar True
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] Última caractere é letra que faz parte de palavra ('apple pie') deve retornar False
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/normal] Última letra após espaço final ('apple pi e ') deve retornar False, pois o último caractere é espaço
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/invalida] String vazia deve retornar False
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/normal] Única letra isolada (sem nenhum espaço) é uma palavra completa, portanto a última letra não faz parte de palavra maior: deve retornar True
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/normal] Letra maiúscula isolada após espaço deve retornar True
    assert check_if_last_char_is_a_letter('hello Z') == True


def test_c7_r1():
    # [R1/normal] Palavra inteira com mais de uma letra no fim, sem espaço antes: deve retornar False
    assert check_if_last_char_is_a_letter('banana') == False


def test_c8_r1():
    # [R1/normal] Última letra de uma palavra maior que termina a frase após espaço ('xyz abc') deve retornar False
    assert check_if_last_char_is_a_letter('xyz abc') == False


def test_c9_r1():
    # [R1/normal] Último caractere é dígito isolado após espaço: não é letra alfabética, deve retornar False
    assert check_if_last_char_is_a_letter('abc 1') == False


def test_c10_r1():
    # [R1/normal] Último caractere é dígito colado em palavra: não é letra, deve retornar False
    assert check_if_last_char_is_a_letter('abc1') == False


def test_c11_r1():
    # [R1/normal] Último caractere é pontuação após letra isolada: não é letra alfabética, deve retornar False
    assert check_if_last_char_is_a_letter('hello a.') == False


def test_c12_r1():
    # [R1/normal] Último caractere é símbolo especial isolado após espaço: deve retornar False
    assert check_if_last_char_is_a_letter('hello !') == False


def test_c13_r1():
    # [R1/fronteira] Apenas um espaço: último caractere não é letra, deve retornar False
    assert check_if_last_char_is_a_letter(' ') == False


def test_c14_r1():
    # [R1/fronteira] Apenas um espaço seguido de letra isolada ' a' (letra precedida de espaço, nada antes): deve retornar True
    assert check_if_last_char_is_a_letter(' a') == True


def test_c15_r1():
    # [R1/fronteira] Múltiplos espaços antes da letra isolada: deve retornar True
    assert check_if_last_char_is_a_letter('word    x') == True


def test_c16_r1():
    # [R1/fronteira] Múltiplos espaços no fim após letra isolada: último caractere é espaço, deve retornar False
    assert check_if_last_char_is_a_letter('word x   ') == False


def test_c17_r1():
    # [R1/fronteira] Caractere de tabulação no fim (não é letra): deve retornar False
    assert check_if_last_char_is_a_letter('word x\t') == False


def test_c18_r1():
    # [R1/fronteira] Quebra de linha no fim (não é letra): deve retornar False
    assert check_if_last_char_is_a_letter('word x\n') == False


def test_c19_r1():
    # [R1/normal] Letra isolada no fim com palavras à esquerda, separada por espaço: deve retornar True
    assert check_if_last_char_is_a_letter('one two three z') == True


def test_c20_r1():
    # [R1/normal] Última letra pertencente a palavra de duas letras ('ab cd'): deve retornar False
    assert check_if_last_char_is_a_letter('ab cd') == False


def test_c21_r1():
    # [R1/normal] Letra acentuada isolada após espaço é caractere alfabético: deve retornar True
    assert check_if_last_char_is_a_letter('texto é') == True


def test_c22_r1():
    # [R1/normal] Letra acentuada colada a palavra ('café'): deve retornar False
    assert check_if_last_char_is_a_letter('café') == False


def test_c23_r1():
    # [R1/invalida] Entrada None não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(None)


def test_c24_r1():
    # [R1/invalida] Entrada inteira não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(123)
