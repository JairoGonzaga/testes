"""Testes gerados pela condição B2 (agente v2) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: uma string com 4 dígitos ímpares (1,3,5,7) gera a frase substituindo todos os 'i' pelo número 4
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com duas strings: a primeira com 1 ímpar e a segunda com 8 ímpares, uma frase por elemento de entrada
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/normal] String composta apenas por dígitos pares produz contagem zero em todas as substituições
    assert odd_count(['2468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/normal] String composta apenas por dígitos ímpares: a contagem é igual ao comprimento da string
    assert odd_count(['13579']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c5_r1():
    # [R1/normal] Mistura de dígitos pares e ímpares com contagem de ímpares diferente de zero e diferente do comprimento
    assert odd_count(['24680135']) == ['the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c6_r1():
    # [R1/normal] Um único dígito ímpar (valor de contagem 1)
    assert odd_count(['7']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c7_r1():
    # [R1/normal] Um único dígito par (valor de contagem 0)
    assert odd_count(['8']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c8_r1():
    # [R1/normal] Três strings com contagens distintas, verificando a ordem e a substituição independente em cada elemento
    assert odd_count(['111', '222', '1357']) == ['the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c9_r1():
    # [R1/normal] Lista com as mesmas strings repetidas: cada posição produz sua própria frase, na mesma ordem
    assert odd_count(['12', '12']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c10_r1():
    # [R1/normal] Strings de comprimentos variados com contagens de ímpares crescentes
    assert odd_count(['9', '99', '999']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c11_r1():
    # [R1/normal] String de dígitos com zero à esquerda: o zero é par e não entra na contagem de ímpares
    assert odd_count(['0501']) == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c12_r1():
    # [R1/normal] Dígitos ímpares alternados com pares na mesma string
    assert odd_count(['1020304050']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c13_r1():
    # [R1/normal] Lista com uma string de dez dígitos todos ímpares, contagem de dois dígitos sendo substituída em todas as posições
    assert odd_count(['1111111111']) == ['the number of odd elements 10n the str10ng 10 of the 10nput.']


def test_c14_r1():
    # [R1/normal] Duas strings com contagens 0 e 1 em sequência, verificando que cada elemento é independente dos demais
    assert odd_count(['246', '3']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c15_r1():
    # [R1/normal] Lista de quatro strings com contagens 1, 2, 3 e 4 em ordem, verificando todas as frases
    assert odd_count(['5', '35', '357', '1357']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c16_r1():
    # [R1/fronteira] Lista vazia de entrada: sem elementos, a saída deve ser uma lista vazia
    assert odd_count([]) == []


def test_c17_r1():
    # [R1/fronteira] Limite inferior da contagem de ímpares com dígito par único (contagem zero)
    assert odd_count(['0']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c18_r1():
    # [R1/fronteira] Limite do primeiro ímpar: o dígito 1 é o menor ímpar e conta como um
    assert odd_count(['1']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c19_r1():
    # [R1/fronteira] Limite do dígito 9 (maior dígito ímpar) como string única, contando como um ímpar
    assert odd_count(['9']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c20_r1():
    # [R1/fronteira] Limite do dígito 8 (maior dígito par) não entra na contagem, resultando em zero
    assert odd_count(['8']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c21_r1():
    # [R1/fronteira] String vazia como elemento: não há dígitos e a contagem é zero
    assert odd_count(['']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c22_r1():
    # [R1/invalida] Elemento da lista que contém um caractere não numérico não é um dígito; a função não está definida para esse caso e deve rejeitar a entrada
    with pytest.raises(ValueError):
        odd_count(['12a4'])
