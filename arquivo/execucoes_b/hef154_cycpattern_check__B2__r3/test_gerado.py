"""Testes gerados pela condição B2 (agente v2) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'abd' não é substring de 'abcd' nem suas rotações ('bda','dab','abd'... rotações de 'abd': 'abd','bda','dab'; nenhuma está em 'abcd')
    assert cycpattern_check('abcd', 'abd') == False


def test_c2_r1():
    # [R1/normal] Segunda palavra é substring direta da primeira
    assert cycpattern_check('hello', 'ell') == True


def test_c3_r1():
    # [R1/normal] 'psus' não aparece em 'whassup' nem como rotação
    assert cycpattern_check('whassup', 'psus') == False


def test_c4_r1():
    # [R1/normal] Rotação de 'baa' ('aab') aparece como substring de 'abab' via rotação 'aba'? Verifica que alguma rotação de 'baa' ('baa','aab','aba') ocorre em 'abab' (ocorre 'aba')
    assert cycpattern_check('abab', 'baa') == True


def test_c5_r1():
    # [R1/normal] 'eeff' e suas rotações ('effe','ffee','feee') não ocorrem em 'efef'
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Rotação de 'simen' ('mens') ocorre em 'himenss'
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/normal] Rotação de 'abc' ('bca') está em 'xxbcaxx' (via rotação, não via a palavra original)
    assert cycpattern_check('xxbcaxx', 'abc') == True


def test_c8_r1():
    # [R1/normal] Rotação de 'abc' ('cab') está em 'xxcabxx'
    assert cycpattern_check('xxcabxx', 'abc') == True


def test_c9_r1():
    # [R1/normal] Palavra idêntica à primeira é substring de si mesma
    assert cycpattern_check('abc', 'abc') == True


def test_c10_r1():
    # [R1/normal] Segunda palavra mais curta e contida na primeira
    assert cycpattern_check('hello', 'h') == True


def test_c11_r1():
    # [R1/normal] Nenhuma letra em comum entre as palavras
    assert cycpattern_check('abc', 'xyz') == False


def test_c12_r1():
    # [R1/normal] Segunda palavra mais longa que a primeira não pode ser substring
    assert cycpattern_check('ab', 'abcd') == False


def test_c13_r1():
    # [R1/fronteira] Mesmo tamanho, palavras iguais (limite superior de substring)
    assert cycpattern_check('ab', 'ab') == True


def test_c14_r1():
    # [R1/fronteira] Mesmo tamanho, rotação de 2 caracteres
    assert cycpattern_check('ab', 'ba') == True


def test_c15_r1():
    # [R1/fronteira] Mesmo tamanho, mesmos caracteres mas não rotação ('ab' vs 'aa')
    assert cycpattern_check('ab', 'aa') == False


def test_c16_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True


def test_c17_r1():
    # [R1/fronteira] Ambas vazias
    assert cycpattern_check('', '') == True


def test_c18_r1():
    # [R1/fronteira] Primeira vazia com segunda não vazia
    assert cycpattern_check('', 'a') == False


def test_c19_r1():
    # [R1/fronteira] Rotação que cruza o fim e o início da primeira palavra ('bca' em 'abcab' ocorre no meio)
    assert cycpattern_check('cab', 'abc') == True


def test_c20_r1():
    # [R1/fronteira] Caracteres repetidos: rotação 'aab' ocorre em 'baab'
    assert cycpattern_check('baab', 'aab') == True


def test_c21_r1():
    # [R1/normal] Maiúsculas e minúsculas são caracteres distintos
    assert cycpattern_check('ABC', 'abc') == False


def test_c22_r1():
    # [R1/invalida] Entrada não string como primeiro argumento
    with pytest.raises(TypeError):
        cycpattern_check(123, 'ab')
