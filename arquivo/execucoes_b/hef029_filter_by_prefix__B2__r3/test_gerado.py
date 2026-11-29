"""Testes gerados pela condição B2 (agente v2) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: filtra strings que começam com 'a'
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string começa com o prefixo
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo
    assert filter_by_prefix(['apple', 'apricot', 'avocado'], 'a') == ['apple', 'apricot', 'avocado']


def test_c5_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    assert filter_by_prefix(['zeta', 'alfa', 'alvo', 'beta', 'ajuda'], 'a') == ['alfa', 'alvo', 'ajuda']


def test_c6_r1():
    # [R1/normal] Prefixo com múltiplos caracteres
    assert filter_by_prefix(['carro', 'cartao', 'casa', 'cara'], 'car') == ['carro', 'cartao']


def test_c7_r1():
    # [R1/normal] Diferenciação de maiúsculas e minúsculas: 'A' não casa com 'a'
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_c8_r1():
    # [R1/normal] Prefixo que aparece no meio da string não deve ser retornado
    assert filter_by_prefix(['banana', 'anana', 'cana'], 'an') == ['anana']


def test_c9_r1():
    # [R1/normal] Strings iguais ao prefixo são retornadas (começam com o prefixo)
    assert filter_by_prefix(['a', 'ab', 'b'], 'a') == ['a', 'ab']


def test_c10_r1():
    # [R1/normal] Strings duplicadas são mantidas no resultado
    assert filter_by_prefix(['ana', 'ana', 'bob'], 'an') == ['ana', 'ana']


def test_c11_r1():
    # [R1/fronteira] Prefixo vazio: toda string começa com a string vazia
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c12_r1():
    # [R1/fronteira] Lista vazia com prefixo vazio retorna lista vazia
    assert filter_by_prefix([], '') == []


def test_c13_r1():
    # [R1/fronteira] String vazia na lista só casa com prefixo vazio
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_c14_r1():
    # [R1/fronteira] Prefixo mais longo que a string não casa
    assert filter_by_prefix(['ab', 'abc'], 'abcd') == []


def test_c15_r1():
    # [R1/fronteira] Prefixo igual à string inteira casa; prefixo de um caractere a mais não
    assert filter_by_prefix(['abc', 'abcd'], 'abc') == ['abc', 'abcd']


def test_c16_r1():
    # [R1/normal] Strings com caracteres especiais e espaços
    assert filter_by_prefix(['#tag', ' tag', 'tag#'], '#') == ['#tag']


def test_c17_r1():
    # [R1/normal] Strings com caracteres Unicode
    assert filter_by_prefix(['ação', 'árvore', 'arte'], 'a') == ['ação', 'arte']


def test_c18_r1():
    # [R1/normal] Lista original não é modificada pela função
    assert filter_by_prefix(['abc', 'bcd'], 'a') == ['abc']


def test_c19_r1():
    # [R1/invalida] Lista de entrada None deve gerar exceção
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_c20_r1():
    # [R1/invalida] Prefixo None deve gerar exceção
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_c21_r1():
    # [R1/invalida] Elemento não-string na lista deve gerar exceção
    with pytest.raises(TypeError):
        filter_by_prefix(['abc', 1, 'axe'], 'a')


def test_c22_r1():
    # [R1/invalida] Prefixo não-string (inteiro) deve gerar exceção
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], 1)
