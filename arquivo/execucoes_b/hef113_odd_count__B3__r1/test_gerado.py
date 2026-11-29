"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Lista com um único elemento de dígitos ímpares e pares misturados (4 ímpares em '1234567')
    r = odd_count(['1234567'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Duas strings na lista, a primeira com 1 ímpar e a segunda com 8 ímpares
    r = odd_count(['3', '11111111'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/normal] Somente dígitos pares na string; a contagem de ímpares deve ser zero
    r = odd_count(['24680'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/normal] Somente dígitos ímpares na string; todos devem ser contados
    r = odd_count(['13579'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c5_r1():
    # [R1/normal] Lista com três strings de tamanhos e paridades diferentes, verificando a ordem de saída
    r = odd_count(['246', '135', '1020'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/normal] Contagem de ímpares em uma string com dígitos ímpares intercalados
    r = odd_count(['5050'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c7_r1():
    # [R1/normal] Lista com strings de mesmo conteúdo repetidas, cada posição deve ser calculada independentemente
    r = odd_count(['9', '9', '9'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c8_r1():
    # [R1/normal] Um único dígito ímpar isolado
    r = odd_count(['7'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c9_r1():
    # [R1/normal] Um único dígito par isolado
    r = odd_count(['8'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c10_r1():
    # [R1/normal] Zero é par, portanto a string '0' deve produzir contagem zero
    r = odd_count(['0'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c11_r1():
    # [R1/normal] Strings de tamanhos diferentes na mesma lista, incluindo uma mais longa
    r = odd_count(['1', '123', '1234567890'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c12_r1():
    # [R1/fronteira] Lista vazia: a saída deve ser uma lista vazia
    r = odd_count([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] String vazia dentro da lista: não há dígitos, a contagem deve ser zero
    r = odd_count([''])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c14_r1():
    # [R1/fronteira] Lista com string vazia seguida de string não vazia, testando a posição do resultado
    r = odd_count(['', '3'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c15_r1():
    # [R1/fronteira] Limite inferior do dígito ímpar: o menor ímpar '1' contado corretamente
    r = odd_count(['1'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c16_r1():
    # [R1/fronteira] Limite superior do dígito ímpar: o maior ímpar '9' contado corretamente
    r = odd_count(['9'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c17_r1():
    # [R1/fronteira] Fronteira entre pares e ímpares: '8' e '9' juntos, esperando contagem um
    r = odd_count(['89'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c18_r1():
    # [R1/fronteira] Fronteira entre pares e ímpares: '0' e '1' juntos, esperando contagem um
    r = odd_count(['01'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c19_r1():
    # [R1/fronteira] Lista com muitas strings curtas para verificar que a saída mantém o mesmo tamanho da entrada
    r = odd_count(['1', '2', '3', '4', '5'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c20_r1():
    # [R1/normal] String longa com alternância de ímpares e pares para verificar a contagem exata
    r = odd_count(['1122334455'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 6n the str6ng 6 of the 6nput.']


def test_c21_r1():
    # [R1/invalida] Entrada com caractere não numérico dentro da string; o comportamento não é definido pelas regras, por isso o caso apenas registra a entrada fora do domínio
    r = odd_count(['12a3'])
    assert type(r).__name__ == 'list'
    assert r == ['the number of odd elements 2n the str2ng 2 of the 2nput.']
