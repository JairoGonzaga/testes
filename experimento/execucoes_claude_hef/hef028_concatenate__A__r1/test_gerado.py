import pytest
from typing import List

from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string.

def test_r1_lista_vazia_retorna_string_vazia():
    # Exemplo da docstring: concatenate([]) == ''
    assert concatenate([]) == ''


def test_r1_concatena_tres_strings_curtas():
    # Exemplo da docstring: concatenate(['a', 'b', 'c']) == 'abc'
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert concatenate(['xyz']) == 'xyz'


def test_r1_preserva_a_ordem_dos_elementos():
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_r1_concatena_strings_multicaracteres():
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


def test_r1_elementos_vazios_nao_alteram_o_resultado():
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_r1_apenas_strings_vazias_retornam_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_preserva_espacos_e_caracteres_especiais():
    assert concatenate(['a ', ' b', '\n', 'c']) == 'a  b\nc'


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(concatenate(['a', 'b']), str)


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    concatenate(entrada)
    assert entrada == ['a', 'b', 'c']
