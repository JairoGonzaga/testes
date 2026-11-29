"""Testes de regressão para concatenate (HumanEval/28 / HumanEvalFix Python/28)."""
import pytest
from typing import List

from alvo import concatenate


# R1 — Concatenar uma lista de strings em uma única string

def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_concatena_tres_strings_simples():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert concatenate(['abc']) == 'abc'


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    assert concatenate(['']) == ''


def test_r1_multiplas_strings_vazias_retornam_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_strings_vazias_nas_extremidades_e_no_meio_sao_ignoradas_na_forma_do_resultado():
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_r1_preserva_a_ordem_dos_elementos():
    assert concatenate(['x', 'y', 'z']) == 'xyz'
    assert concatenate(['z', 'y', 'x']) == 'zyx'


def test_r1_nao_adiciona_separadores_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'


def test_r1_preserva_espacos_em_branco():
    assert concatenate(['a ', ' b']) == 'a  b'
    assert concatenate([' ', ' ']) == '  '


def test_r1_preserva_quebras_de_linha_e_tabulacoes():
    assert concatenate(['a\n', 'b\t', 'c']) == 'a\nb\tc'


def test_r1_preserva_maiusculas_e_minusculas():
    assert concatenate(['Ab', 'CD', 'eF']) == 'AbCDeF'


def test_r1_preserva_caracteres_unicode():
    assert concatenate(['ção', 'ã', '中文', '😀']) == 'ção ã中文😀'.replace(' ', '')


def test_r1_preserva_digitos_e_pontuacao():
    assert concatenate(['1', '2', '.', '3']) == '12.3'


def test_r1_muitos_elementos():
    entrada = [str(i) for i in range(1000)]
    assert concatenate(entrada) == ''.join(entrada)


def test_r1_string_longa_unica():
    s = 'a' * 100_000
    assert concatenate([s]) == s


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    copia = list(entrada)
    concatenate(entrada)
    assert entrada == copia


def test_r1_retorna_tipo_str():
    resultado = concatenate(['a', 'b'])
    assert isinstance(resultado, str)
    assert isinstance(concatenate([]), str)


def test_r1_aceita_lista_de_tuplas_iteravel_nao_list_nao_suportado_mas_tuple_de_strings_funciona():
    # ''.join aceita qualquer iterável de strings
    assert concatenate(('a', 'b', 'c')) == 'abc'


def test_r1_gerador_de_strings_funciona():
    assert concatenate(s for s in ['a', 'b']) == 'ab'


# Entradas inválidas: o código delega a ''.join, que levanta TypeError
# para elementos que não são str. Fixamos esse comportamento atual.

def test_r1_elemento_nao_string_levanta_type_error_inteiro():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'b'])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(['a', None])


def test_r1_elemento_bytes_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate([b'a', b'b'])


def test_r1_entrada_string_em_vez_de_lista_concatena_caracteres():
    # Comportamento atual: iterar sobre str produz caracteres, que são concatenados
    assert concatenate('abc') == 'abc'


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(5)
