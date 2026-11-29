"""Testes gerados pela condição B2 (agente v2) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Ambas as listas vazias: total de caracteres iguais (0), retorna a primeira lista
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 6 caracteres e lst2 tem 4, lst2 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 7 caracteres e lst2 tem 16, lst1 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 7 caracteres e lst2 tem 6, lst2 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 1 caractere e lst2 tem 5, lst1 é menor e é retornada
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/normal] lst1 vazia (0 caracteres) e lst2 não vazia: lst1 é menor e é retornada
    assert total_match([], ['a']) == []


def test_c7_r1():
    # [R1/normal] lst2 vazia (0 caracteres) e lst1 não vazia: lst2 é menor e é retornada
    assert total_match(['a'], []) == []


def test_c8_r1():
    # [R1/normal] lst1 com mais caracteres que lst2 (lst2 com string única menor): retorna lst2
    assert total_match(['abcd'], ['ab']) == ['ab']


def test_c9_r1():
    # [R1/normal] lst1 com menos caracteres que lst2 (lst1 com string única menor): retorna lst1
    assert total_match(['ab'], ['abcd']) == ['ab']


def test_c10_r1():
    # [R1/normal] Total de caracteres é a soma de todas as strings, não o número de strings: lst1 com 2 strings de 1 caractere (total 2) e lst2 com 1 string de 3 caracteres (total 3), lst1 é menor
    assert total_match(['a', 'b'], ['abc']) == ['a', 'b']


def test_c11_r1():
    # [R1/normal] Listas com mesmo número de strings mas tamanhos totais diferentes: lst2 tem total menor e é retornada
    assert total_match(['aaa', 'bb'], ['c', 'd']) == ['c', 'd']


def test_c12_r1():
    # [R1/normal] Caso com strings de comprimento zero: lst1 com total 0 e lst2 com total 2, lst1 é retornada
    assert total_match(['', ''], ['ab']) == ['', '']


def test_c13_r1():
    # [R1/normal] Strings com espaços e caracteres especiais são contados como caracteres: lst1 com total 4 e lst2 com total 3, lst2 é retornada
    assert total_match(['a b', 'c'], ['x-y']) == ['x-y']


def test_c14_r1():
    # [R1/normal] Diferença de caracteres em uma única unidade: lst1 total 3 e lst2 total 4, lst1 é retornada
    assert total_match(['abc'], ['abcd']) == ['abc']


def test_c15_r1():
    # [R1/fronteira] Empate no total de caracteres com listas de tamanhos diferentes (lst1 com 2 strings, lst2 com 1 string, ambas com total 4): retorna a primeira lista
    assert total_match(['ab', 'cd'], ['abcd']) == ['ab', 'cd']


def test_c16_r1():
    # [R1/fronteira] Empate com lst1 vazia e lst2 com total zero de caracteres (lista com string vazia): retorna a primeira lista
    assert total_match([], ['']) == []


def test_c17_r1():
    # [R1/fronteira] Empate com listas idênticas: retorna a primeira lista
    assert total_match(['xy'], ['xy']) == ['xy']


def test_c18_r1():
    # [R1/fronteira] Empate com conteúdos diferentes e mesmo total de caracteres: retorna a primeira lista (e não a segunda)
    assert total_match(['ab'], ['cd']) == ['ab']


def test_c19_r1():
    # [R1/fronteira] Empate com caso de maior similaridade e mesmo número de strings: retorna a primeira lista
    assert total_match(['hello', 'w'], ['hi', 'there']) == ['hello', 'w']


def test_c20_r1():
    # [R1/fronteira] Diferença mínima: lst2 com um caractere a menos que lst1 (total 5 vs 4), lst2 é retornada
    assert total_match(['abcde'], ['abcd']) == ['abcd']


def test_c21_r1():
    # [R1/normal] Listas maiores com total de caracteres em favor de lst2: retorna lst2
    assert total_match(['aaaa', 'bbbb'], ['c', 'd', 'e', 'f', 'g']) == ['c', 'd', 'e', 'f', 'g']


def test_c22_r1():
    # [R1/normal] Entrada com strings de caracteres unicode: lst1 total 2 e lst2 total 3, lst1 é retornada
    assert total_match(['é', 'ü'], ['ção']) == ['é', 'ü']


def test_c23_r1():
    # [R1/normal] Uma lista com muitas strings curtas contra uma com poucas strings longas: total menor em lst2, retorna lst2
    assert total_match(['a', 'b', 'c', 'd', 'e'], ['xxxxxx']) == ['xxxxxx']
