import pytest
from typing import List

from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string.

def test_r1_lista_vazia_retorna_string_vazia():
    # Exemplo da docstring: concatenate([]) == ''
    assert concatenate([]) == ''


def test_r1_concatena_strings_de_um_caractere():
    # Exemplo da docstring: concatenate(['a', 'b', 'c']) == 'abc'
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert concatenate(['abc']) == 'abc'


def test_r1_concatena_strings_de_tamanhos_variados_na_ordem_original():
    assert concatenate(['ab', 'cde', 'f']) == 'abcdef'


def test_r1_preserva_a_ordem_dos_elementos():
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_r1_elementos_vazios_nao_alteram_o_resultado():
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_r1_lista_apenas_com_strings_vazias_retorna_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_nao_adiciona_separador_entre_elementos():
    assert concatenate(['foo', 'bar']) == 'foobar'


def test_r1_preserva_espacos_e_caracteres_especiais():
    assert concatenate(['a b', ' ', 'c\n']) == 'a b c\n'


def test_r1_preserva_caracteres_unicode():
    assert concatenate(['olá', ' ', 'mundo']) == 'olá mundo'


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    concatenate(entrada)
    assert entrada == ['a', 'b', 'c']
