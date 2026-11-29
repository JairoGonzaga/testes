"""Testes gerados pela condição B2 (agente v2) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Palavra com mais caracteres únicos é retornada (exemplo 'string' com 6 únicos vs 'name' com 4 e 'of' com 2)
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate em caracteres únicos: retorna a palavra lexicograficamente menor ('enam' antes de 'game' e 'name')
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com muitos caracteres repetidos perde para palavras com mais caracteres únicos ('aaaaaaa' tem 1 único)
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'bb'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'aaaaaaa' vence com 1 caractere único apenas quando as demais também têm 1 único, empate resolvido lexicograficamente ('aaaaaaa' < 'bb' < 'cc')
    assert find_max(['cc', 'bb', 'aaaaaaa']) == 'aaaaaaa'


def test_c5_r1():
    # [R1/normal] Lista com uma única palavra retorna essa palavra
    assert find_max(['hello']) == 'hello'


def test_c6_r1():
    # [R1/normal] Palavra com todos os caracteres distintos vence palavra mais longa com repetições
    assert find_max(['abcdef', 'aabbccddeeff']) == 'abcdef'


def test_c7_r1():
    # [R1/normal] Contagem considera caracteres únicos, não tamanho: 'abc' (3 únicos) vence 'aabbbcc' (3 únicos) por ordem lexicográfica empatando
    assert find_max(['aabbbcc', 'abc']) == 'aabbbcc'


def test_c8_r1():
    # [R1/normal] Desempate lexicográfico entre duas palavras de mesmo número de únicos com ordem invertida na lista
    assert find_max(['zxy', 'abc', 'mno']) == 'abc'


def test_c9_r1():
    # [R1/normal] Palavra de maior contagem única no meio da lista é selecionada
    assert find_max(['ab', 'abcd', 'abc']) == 'abcd'


def test_c10_r1():
    # [R1/normal] Maior número de únicos com letras maiúsculas e minúsculas tratadas como caracteres distintos
    assert find_max(['aA', 'ab', 'Ab']) == 'Ab'


def test_c11_r1():
    # [R1/normal] Empate entre palavras de mesmo comprimento e mesmos únicos resolvido pela ordem lexicográfica
    assert find_max(['bca', 'abc', 'cab']) == 'abc'


def test_c12_r1():
    # [R1/normal] Palavras com caracteres repetidos entre si: 'aab' (2 únicos) e 'xyz' (3 únicos) -> 'xyz'
    assert find_max(['aab', 'xyz']) == 'xyz'


def test_c13_r1():
    # [R1/fronteira] Duas palavras idênticas no conjunto retornam a própria palavra
    assert find_max(['same', 'same']) == 'same'


def test_c14_r1():
    # [R1/fronteira] Palavra única com um caractere
    assert find_max(['a']) == 'a'


def test_c15_r1():
    # [R1/fronteira] Empate entre string de um caractere e outra de um caractere distinto: menor lexicograficamente
    assert find_max(['b', 'a']) == 'a'


def test_c16_r1():
    # [R1/fronteira] Prefixo é lexicograficamente menor que a string que o contém em empate de únicos
    assert find_max(['abcx', 'abc']) == 'abc'


def test_c17_r1():
    # [R1/fronteira] Diferença de um único caractere único decide o vencedor (3 vs 2)
    assert find_max(['abc', 'abx']) == 'abc'


def test_c18_r1():
    # [R1/fronteira] Palavra com todos os caracteres iguais contra palavra com dois únicos: vence a de dois únicos
    assert find_max(['zzzzz', 'yx']) == 'yx'


def test_c19_r1():
    # [R1/fronteira] Espaço e símbolos contam como caracteres únicos
    assert find_max(['a b', 'ab']) == 'a b'


def test_c20_r1():
    # [R1/invalida] Lista vazia não possui palavra a retornar
    with pytest.raises(ValueError):
        find_max([])
