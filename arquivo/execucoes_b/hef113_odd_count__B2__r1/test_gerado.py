"""Testes gerados pela condição B2 (agente v2) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: uma string com 4 dígitos ímpares (1,3,5,7) gera a frase com 4 substituído em todas as posições
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com duas strings; a saída preserva a ordem e cada elemento usa sua própria contagem
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/normal] String composta somente por dígitos pares produz contagem 0
    assert odd_count(['02468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/normal] Apenas o dígito 0 (par) resulta em contagem 0
    assert odd_count(['0']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c5_r1():
    # [R1/normal] Apenas o dígito 1 (ímpar) resulta em contagem 1
    assert odd_count(['1']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/normal] Dígito 9 (ímpar) resulta em contagem 1
    assert odd_count(['9']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c7_r1():
    # [R1/normal] Todos os dígitos ímpares de 1 a 9 contam 5 ímpares
    assert odd_count(['13579']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c8_r1():
    # [R1/normal] Todos os dígitos pares de 0 a 8 contam 0 ímpares
    assert odd_count(['02468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c9_r1():
    # [R1/normal] Dígitos repetidos ímpares são contados individualmente (3 ímpares em 1 3 5 com repetições)
    assert odd_count(['1115']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c10_r1():
    # [R1/normal] Mistura de pares e ímpares: contagem apenas dos ímpares (2 ímpares em 2 1 4 6 3)
    assert odd_count(['21463']) == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c11_r1():
    # [R1/normal] Lista com uma única string de vários dígitos ímpares repetidos
    assert odd_count(['999999']) == ['the number of odd elements 6n the str6ng 6 of the 6nput.']


def test_c12_r1():
    # [R1/normal] Três strings diferentes mantêm a ordem e contagens independentes
    assert odd_count(['2', '13', '246']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c13_r1():
    # [R1/normal] Strings com contagens diferentes geram saídas distintas na ordem da entrada
    assert odd_count(['7', '77', '777']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c14_r1():
    # [R1/normal] Cada substituição de i usa o mesmo número de ímpares (formato com 10 ímpares, dois dígitos)
    assert odd_count(['1111111111']) == ['the number of odd elements 10n the str10ng 10 of the 10nput.']


def test_c15_r1():
    # [R1/normal] Lista vazia devolve lista vazia (nenhum elemento a processar)
    assert odd_count([]) == []


def test_c16_r1():
    # [R1/fronteira] Fronteira inferior: string de um único dígito par (0) resulta em 0 ímpares
    assert odd_count(['8']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c17_r1():
    # [R1/fronteira] Fronteira: string de um único dígito ímpar (1) resulta em 1 ímpar, lado oposto ao caso par
    assert odd_count(['8', '1']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c18_r1():
    # [R1/fronteira] Fronteira: string longa de dígitos pares produz contagem 0 sem confundir com ausência de elementos
    assert odd_count(['2222222222222222']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c19_r1():
    # [R1/fronteira] Fronteira com entrada de lista de tamanho 1 versus lista vazia: a saída tem exatamente um elemento
    assert odd_count(['5']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c20_r1():
    # [R1/normal] Strings com zeros à esquerda mantêm a contagem dos ímpares
    assert odd_count(['0013']) == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c21_r1():
    # [R1/normal] Exemplo com dígitos alternados ímpares e pares: 5 ímpares em 1234567890 1 3 5 7 9
    assert odd_count(['1234567890']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']
