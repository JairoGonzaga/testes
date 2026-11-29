"""Testes gerados pela condição B2 (agente v2) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Palavra com mais caracteres únicos vence ("string" tem 6 únicos, "name" 4, "of" 2)
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate em caracteres únicos: retorna a primeira em ordem lexicográfica ("enam" < "game" < "name")
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com caracteres repetidos perde para palavra com mais caracteres únicos, mesmo sendo a primeira
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'aaaaaaa'


def test_c4_r1():
    # [R1/normal] Lista com uma única palavra retorna essa palavra
    assert find_max(['hello']) == 'hello'


def test_c5_r1():
    # [R1/normal] Contagem considera caracteres únicos e não o tamanho da string: "abcd" (4 únicos) vence "aabbccdd" (4 únicos, empate) pela ordem lexicográfica? "aabbccdd" < "abcd", logo deve vencer "aabbccdd"
    assert find_max(['abcd', 'aabbccdd']) == 'aabbccdd'


def test_c6_r1():
    # [R1/normal] Palavra mais longa com menos caracteres únicos não vence palavra curta com mais únicos
    assert find_max(['aaaaaaaaaa', 'abc']) == 'abc'


def test_c7_r1():
    # [R1/normal] Desempate lexicográfico com maiúscula precedendo minúscula conforme ordem ASCII ("Abc" < "abc")
    assert find_max(['abc', 'Abc']) == 'Abc'


def test_c8_r1():
    # [R1/normal] Desempate lexicográfico entre palavras de mesmo número de únicos com prefixos diferentes ("ab" < "ac")
    assert find_max(['ac', 'ab']) == 'ab'


def test_c9_r1():
    # [R1/normal] Prefixo vem antes na ordem lexicográfica: "ab" < "abc", ambas com 2 únicos ('ab' tem 2, 'abc' tem 3) — teste de empate real com mesma contagem: "abb" e "ab" têm 2 únicos cada, "ab" é prefixo e deve ve
    assert find_max(['abb', 'ab']) == 'ab'


def test_c10_r1():
    # [R1/normal] Vários candidatos com o mesmo máximo: escolhe a menor lexicograficamente entre todos
    assert find_max(['zxy', 'abc', 'mno', 'bca']) == 'abc'


def test_c11_r1():
    # [R1/normal] Máximo único no meio da lista é retornado independentemente da posição
    assert find_max(['aa', 'abcd', 'ab']) == 'abcd'


def test_c12_r1():
    # [R1/normal] Todas as palavras com um único caractere distinto: retorna a menor lexicograficamente
    assert find_max(['bbb', 'aaa', 'ccc']) == 'aaa'


def test_c13_r1():
    # [R1/normal] Caracteres não alfabéticos contam como caracteres únicos
    assert find_max(['a1b2', 'abcd']) == 'a1b2'


def test_c14_r1():
    # [R1/normal] Palavras com caracteres de espaço/pontuação: '!' e '?' são únicos distintos; "a!?" tem 3 únicos e vence "abc"? Não: ambos têm 3, desempate lexicográfico: "a!?" < "abc" pois '!' (33) < 'b'
    assert find_max(['abc', 'a!?']) == 'a!?'


def test_c15_r1():
    # [R1/normal] Palavras de tamanhos muito diferentes com o mesmo número de únicos: desempate lexicográfico ignora tamanho
    assert find_max(['abcdefgh', 'abcdefghijk']) == 'abcdefghijk'


def test_c16_r1():
    # [R1/fronteira] Duas palavras com exatamente 1 caractere único cada, desempate lexicográfico
    assert find_max(['b', 'a']) == 'a'


def test_c17_r1():
    # [R1/fronteira] Palavra vazia tem 0 caracteres únicos e perde para qualquer palavra não vazia
    assert find_max(['', 'a']) == 'a'


def test_c18_r1():
    # [R1/fronteira] Lista composta apenas de palavras vazias retorna string vazia
    assert find_max(['', '']) == ''


def test_c19_r1():
    # [R1/fronteira] Palavra vazia com único candidato não vazio na mesma lista, em posição final
    assert find_max(['xy', '']) == 'xy'


def test_c20_r1():
    # [R1/fronteira] Limite de diferença de uma unidade em caracteres únicos: 'abc' (3) vence 'abb' (2) mesmo sendo lexicograficamente posterior
    assert find_max(['abb', 'abc']) == 'abc'


def test_c21_r1():
    # [R1/invalida] Lista vazia não possui palavra para retornar; a especificação não define o comportamento, portanto não há expectativa de exceção definida pelas regras
    with pytest.raises(ValueError):
        find_max([])
