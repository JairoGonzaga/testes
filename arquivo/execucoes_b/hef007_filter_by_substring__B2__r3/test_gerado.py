"""Testes gerados pela condição B2 (agente v2) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: filtra strings que contêm 'a'
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém a substring, retorna lista vazia
    assert filter_by_substring(['abc', 'bcd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm a substring, todas são retornadas
    assert filter_by_substring(['aa', 'ba', 'cab'], 'a') == ['aa', 'ba', 'cab']


def test_c5_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    assert filter_by_substring(['xa', 'b', 'ya', 'c', 'za'], 'a') == ['xa', 'ya', 'za']


def test_c6_r1():
    # [R1/normal] Substring de múltiplos caracteres é reconhecida como subsequência contígua
    assert filter_by_substring(['hello world', 'help', 'world', 'wild'], 'wor') == ['hello world', 'world']


def test_c7_r1():
    # [R1/normal] Substring que ocorre no meio da string é encontrada
    assert filter_by_substring(['abcdef', 'xyz'], 'cde') == ['abcdef']


def test_c8_r1():
    # [R1/normal] Substring no início da string é encontrada
    assert filter_by_substring(['abcdef', 'bcdef'], 'abc') == ['abcdef']


def test_c9_r1():
    # [R1/normal] Substring no fim da string é encontrada
    assert filter_by_substring(['abcdef', 'abcxyz'], 'xyz') == ['abcxyz']


def test_c10_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'A' não casa com 'a'
    assert filter_by_substring(['Apple', 'apple', 'BANANA'], 'a') == ['apple']


def test_c11_r1():
    # [R1/normal] Strings repetidas na entrada são retornadas repetidas
    assert filter_by_substring(['cat', 'cat', 'dog'], 'c') == ['cat', 'cat']


def test_c12_r1():
    # [R1/normal] Substring com caracteres especiais é tratada literalmente
    assert filter_by_substring(['a.b', 'ab', 'a*b'], '.') == ['a.b']


def test_c13_r1():
    # [R1/fronteira] Substring vazia está contida em toda string, todas retornadas
    assert filter_by_substring(['abc', '', 'x'], '') == ['abc', '', 'x']


def test_c14_r1():
    # [R1/fronteira] Substring vazia com lista vazia retorna lista vazia
    assert filter_by_substring([], '') == []


def test_c15_r1():
    # [R1/fronteira] String vazia na lista só casa com substring vazia (não casa com 'a')
    assert filter_by_substring(['', 'a', 'ba'], 'a') == ['a', 'ba']


def test_c16_r1():
    # [R1/fronteira] Substring mais longa que a string não casa
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_c17_r1():
    # [R1/fronteira] Substring igual à string inteira casa
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_c18_r1():
    # [R1/fronteira] Substring de um único caractere igual a toda a string casa
    assert filter_by_substring(['a', 'b'], 'a') == ['a']


def test_c19_r1():
    # [R1/fronteira] Lista com um único elemento que casa
    assert filter_by_substring(['xyz'], 'y') == ['xyz']


def test_c20_r1():
    # [R1/fronteira] Lista com um único elemento que não casa
    assert filter_by_substring(['xyz'], 'a') == []


def test_c21_r1():
    # [R1/normal] Strings com espaços são tratadas como texto comum
    assert filter_by_substring(['a b', 'ab', ' '], ' ') == ['a b', ' ']


def test_c22_r1():
    # [R1/normal] Caracteres Unicode são comparados corretamente
    assert filter_by_substring(['café', 'cha', 'naïve'], 'é') == ['café']


def test_c23_r1():
    # [R1/invalida] Entrada não-lista (string) para o parâmetro strings deve gerar erro de tipo
    with pytest.raises(TypeError):
        filter_by_substring('abc', 'a')


def test_c24_r1():
    # [R1/invalida] Substring não-string (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)


def test_c25_r1():
    # [R1/invalida] Elemento não-string dentro da lista deve gerar erro de tipo
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 5], 'a')
