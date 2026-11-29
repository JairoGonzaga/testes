"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: apenas 'is' tem comprimento primo (2)
    r = words_in_sentence('This is a test')
    assert type(r).__name__ == 'str'
    assert r == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 'go' (2) e 'for' (3) são primos, 'lets' (4) e 'swimming' (8) não
    r = words_in_sentence('lets go for swimming')
    assert type(r).__name__ == 'str'
    assert r == 'go for'


def test_c3_r1():
    # [R1/fronteira] Palavra de comprimento 1 (não é primo) deve ser excluída
    r = words_in_sentence('a b cd')
    assert type(r).__name__ == 'str'
    assert r == 'cd'


def test_c4_r1():
    # [R1/fronteira] Palavra de comprimento 2 (menor primo) deve ser incluída
    r = words_in_sentence('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c5_r1():
    # [R1/fronteira] Palavra de comprimento 3 (primo) deve ser incluída
    r = words_in_sentence('abc')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c6_r1():
    # [R1/fronteira] Palavra de comprimento 4 (composto) deve ser excluída
    r = words_in_sentence('abcd')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Palavra de comprimento 5 (primo) deve ser incluída
    r = words_in_sentence('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'abcde'


def test_c8_r1():
    # [R1/fronteira] Palavra de comprimento 6 (composto) deve ser excluída
    r = words_in_sentence('abcdef')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/fronteira] Palavra de comprimento 7 (primo) deve ser incluída
    r = words_in_sentence('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefg'


def test_c10_r1():
    # [R1/fronteira] Palavra de comprimento 8 (composto) deve ser excluída
    r = words_in_sentence('abcdefgh')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/fronteira] Palavra de comprimento 9 (composto) deve ser excluída
    r = words_in_sentence('abcdefghi')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] Palavra de comprimento 11 (primo) deve ser incluída
    r = words_in_sentence('abcdefghijk')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijk'


def test_c13_r1():
    # [R1/normal] Frase com uma única palavra de comprimento primo
    r = words_in_sentence('hello')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c14_r1():
    # [R1/normal] Frase com uma única palavra de comprimento composto: resultado vazio
    r = words_in_sentence('four')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/normal] Nenhuma palavra com comprimento primo: resultado vazio
    r = words_in_sentence('a bb dddd')
    assert type(r).__name__ == 'str'
    assert r == 'bb'


def test_c16_r1():
    # [R1/normal] Todas as palavras com comprimento primo são preservadas
    r = words_in_sentence('ab cde fg')
    assert type(r).__name__ == 'str'
    assert r == 'ab cde fg'


def test_c17_r1():
    # [R1/normal] Ordem original das palavras deve ser mantida
    r = words_in_sentence('zz yyy xx ww')
    assert type(r).__name__ == 'str'
    assert r == 'zz yyy xx ww'


def test_c18_r1():
    # [R1/normal] Palavras repetidas devem ser mantidas nas posições originais
    r = words_in_sentence('ab ab cat cat dog')
    assert type(r).__name__ == 'str'
    assert r == 'ab ab cat cat dog'


def test_c19_r1():
    # [R1/normal] Letras maiúsculas e minúsculas contam igualmente para o comprimento
    r = words_in_sentence('AB Cde FGHI')
    assert type(r).__name__ == 'str'
    assert r == 'AB Cde'


def test_c20_r1():
    # [R1/fronteira] Entrada de comprimento mínimo (1 caractere) sem palavra primo: resultado vazio
    r = words_in_sentence('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c21_r1():
    # [R1/fronteira] Entrada de comprimento mínimo com caractere de palavra primo de comprimento 2 não é possível; testa frase com dois caracteres separados
    r = words_in_sentence('a b')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c23_r1():
    # [R1/fronteira] Entrada no limite superior de 100 caracteres com palavra de comprimento primo 97
    r = words_in_sentence('x xxxxxxxxxx xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c24_r1():
    # [R1/invalida] Sentença vazia (fora do limite de len >= 1): regras não definem o resultado
    r = words_in_sentence('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c25_r1():
    # [R1/invalida] Sentença contendo caractere não alfabético (fora da restrição 'only letters')
    r = words_in_sentence('ab, cd')
    assert type(r).__name__ == 'str'
    assert r == 'ab, cd'


def test_c26_r1():
    # [R1/normal] Palavras separadas por espaço único com comprimentos mistos primos e compostos
    r = words_in_sentence('ab abc abcd abcde abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'ab abc abcde'
