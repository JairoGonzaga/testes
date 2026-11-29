"""Testes gerados pela condição B2 (agente v2) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: uma string com 4 dígitos ímpares (1,3,5,7) substitui todos os 'i' por 4
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com duas strings: '3' tem 1 ímpar e '11111111' tem 8 ímpares
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/normal] String composta apenas por dígitos pares resulta em contagem 0
    assert odd_count(['02468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/normal] String com dígitos ímpares e pares misturados: '13579' tem 5 ímpares
    assert odd_count(['13579']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c5_r1():
    # [R1/normal] Contagem de ímpares em string com dígitos mistos '2468135' (3 ímpares)
    assert odd_count(['2468135']) == ['the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c6_r1():
    # [R1/normal] Apenas o dígito 9 (ímpar) em string de um caractere
    assert odd_count(['9']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c7_r1():
    # [R1/normal] Apenas o dígito 0 (par) em string de um caractere
    assert odd_count(['0']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c8_r1():
    # [R1/normal] Cada elemento da saída corresponde à sua string de entrada na mesma ordem (três strings)
    assert odd_count(['111', '222', '13']) == ['the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c9_r1():
    # [R1/normal] Strings com contagens de ímpares diferentes e iguais, preservando a ordem
    assert odd_count(['5', '55', '555', '5555']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.', 'the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c10_r1():
    # [R1/normal] Entrada com dez dígitos ímpares na mesma string (contagem de dois dígitos)
    assert odd_count(['1111111111']) == ['the number of odd elements 10n the str10ng 10 of the 10nput.']


def test_c11_r1():
    # [R1/normal] Os dígitos 1 a 9 aparecem numa mesma string: há 5 ímpares (1,3,5,7,9)
    assert odd_count(['123456789']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']


def test_c12_r1():
    # [R1/normal] Uma string com zeros à esquerda e ímpares conta apenas os ímpares: '0013' tem 2
    assert odd_count(['0013']) == ['the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c13_r1():
    # [R1/fronteira] Lista de entrada com um único elemento produz lista de saída com um único elemento
    assert odd_count(['7']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c14_r1():
    # [R1/fronteira] Lista vazia de entrada produz lista vazia de saída
    assert odd_count([]) == []


def test_c15_r1():
    # [R1/fronteira] Limite inferior de contagem: string com todos os dígitos pares (zero ímpares) já coberta por C3; aqui string vazia não é dígitos válidos, portanto apenas verifica-se o limite com dígito par único '8'
    assert odd_count(['8']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c16_r1():
    # [R1/fronteira] Lista com muitas strings (cinco) preserva o número de elementos e a ordem
    assert odd_count(['1', '2', '3', '4', '5']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c17_r1():
    # [R1/normal] Cada string da entrada gera uma saída independente: '24' (0) e '135' (3)
    assert odd_count(['24', '135']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.', 'the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c18_r1():
    # [R1/normal] Strings longas com alternância de ímpares e pares: '1020304050' tem 1 ímpar? Não: ímpares são apenas 0 e 1... conta correta: dígitos 1,0,2,0,3,0,4,0,5,0 -> ímpares 1,3,5 = 3
    assert odd_count(['1020304050']) == ['the number of odd elements 3n the str3ng 3 of the 3nput.']


def test_c19_r1():
    # [R1/normal] Duas strings com o mesmo número de ímpares geram saídas idênticas exceto pelo conteúdo original, mas a contagem é a mesma (2)
    assert odd_count(['13', '57']) == ['the number of odd elements 2n the str2ng 2 of the 2nput.', 'the number of odd elements 2n the str2ng 2 of the 2nput.']


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (um inteiro) não é coberta pelas regras; a especificação não define o comportamento, portanto não se testa aqui
    assert odd_count(['1']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']
