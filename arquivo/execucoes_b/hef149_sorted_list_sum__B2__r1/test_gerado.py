"""Testes gerados pela condição B2 (agente v2) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove palavras de comprimento ímpar e retorna as restantes ordenadas
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: ordenação ascendente por comprimento e remoção dos ímpares
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia
    assert sorted_list_sum([]) == []


def test_c4_r1():
    # [R1/normal] Todas as palavras de comprimento ímpar são removidas, resultando em lista vazia
    assert sorted_list_sum(['a', 'abc', 'xyz']) == []


def test_c5_r1():
    # [R1/normal] Todas as palavras de comprimento par são mantidas
    assert sorted_list_sum(['ab', 'cd', 'ef']) == ['ab', 'cd', 'ef']


def test_c6_r1():
    # [R1/normal] Palavras de mesmo comprimento devem ser ordenadas alfabeticamente
    assert sorted_list_sum(['dd', 'ba', 'ca', 'ab']) == ['ab', 'ba', 'ca', 'dd']


def test_c7_r1():
    # [R1/normal] Ordenação ascendente por comprimento com palavras de comprimentos pares variados
    assert sorted_list_sum(['abcd', 'ab', 'xxxxxx', 'zz']) == ['ab', 'zz', 'abcd', 'xxxxxx']


def test_c8_r1():
    # [R1/normal] Duplicatas são mantidas no resultado
    assert sorted_list_sum(['aa', 'aa', 'b']) == ['aa', 'aa']


def test_c9_r1():
    # [R1/normal] Duplicatas de comprimento par são mantidas e ordenadas
    assert sorted_list_sum(['cd', 'ab', 'cd', 'ab']) == ['ab', 'ab', 'cd', 'cd']


def test_c10_r1():
    # [R1/normal] Ordem original não influencia o resultado final
    assert sorted_list_sum(['xxxx', 'aa', 'bbbb', 'cc']) == ['aa', 'cc', 'bbbb', 'xxxx']


def test_c11_r1():
    # [R1/normal] Lista com um único elemento de comprimento par é retornada intacta
    assert sorted_list_sum(['ab']) == ['ab']


def test_c12_r1():
    # [R1/normal] Lista com um único elemento de comprimento ímpar resulta em lista vazia
    assert sorted_list_sum(['abc']) == []


def test_c13_r1():
    # [R1/fronteira] Palavra de comprimento zero (string vazia) é par e deve ser mantida
    assert sorted_list_sum(['', 'a', 'ab']) == ['', 'ab']


def test_c14_r1():
    # [R1/fronteira] Limite inferior: comprimento 1 (ímpar) é removido e comprimento 2 (par) é mantido
    assert sorted_list_sum(['a', 'bb']) == ['bb']


def test_c15_r1():
    # [R1/fronteira] Comprimentos adjacentes 3 (ímpar) e 4 (par): apenas o de comprimento par permanece
    assert sorted_list_sum(['abc', 'abcd']) == ['abcd']


def test_c16_r1():
    # [R1/normal] Strings com caracteres especiais e espaços contam como caracteres para o comprimento
    assert sorted_list_sum(['a b', '!!', 'x y z w']) == ['!!', 'x y z w']


def test_c17_r1():
    # [R1/normal] Ordenação alfabética é feita pela ordem lexicográfica dentro do mesmo comprimento
    assert sorted_list_sum(['zz', 'aa', 'mm', 'bb']) == ['aa', 'bb', 'mm', 'zz']


def test_c18_r1():
    # [R1/normal] Lista com muitos comprimentos pares e ímpares misturados
    assert sorted_list_sum(['aaaa', 'b', 'cc', 'ddd', 'eeeeee', 'ff', 'g']) == ['cc', 'ff', 'aaaa', 'eeeeee']


def test_c19_r1():
    # [R1/normal] Strings com letras maiúsculas e minúsculas são ordenadas pela ordem lexicográfica padrão
    assert sorted_list_sum(['Bb', 'Aa', 'aa']) == ['Aa', 'Bb', 'aa']


def test_c20_r1():
    # [R1/normal] Lista de comprimento par com todas as palavras iguais é mantida inteira
    assert sorted_list_sum(['xy', 'xy', 'xy']) == ['xy', 'xy', 'xy']
