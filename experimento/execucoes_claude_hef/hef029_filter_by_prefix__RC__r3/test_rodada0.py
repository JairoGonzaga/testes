import pytest
from typing import List

from alvo import filter_by_prefix


# R1 — Filtra a lista mantendo apenas as strings que começam com o prefixo.


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazia():
    assert filter_by_prefix(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_as_strings_comecam_com_prefixo():
    assert filter_by_prefix(['apple', 'apricot', 'avocado'], 'a') == ['apple', 'apricot', 'avocado']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['ab3', 'xa', 'ab1', 'ab2'], 'ab') == ['ab3', 'ab1', 'ab2']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['ab', 'cd', 'ab', 'ab'], 'ab') == ['ab', 'ab', 'ab']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    # startswith('') é sempre True
    entrada = ['abc', '', 'xyz']
    assert filter_by_prefix(entrada, '') == ['abc', '', 'xyz']


def test_r1_string_vazia_com_prefixo_nao_vazio_nao_e_incluida():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_r1_string_vazia_com_prefixo_vazio_e_incluida():
    assert filter_by_prefix([''], '') == ['']


def test_r1_prefixo_igual_a_string_inteira_e_incluido():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefixo_maior_que_string_nao_e_incluido():
    assert filter_by_prefix(['ab'], 'abc') == []


def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_prefixo_no_meio_da_string_nao_e_incluido():
    assert filter_by_prefix(['xabc', 'abcx'], 'abc') == ['abcx']


def test_r1_prefixo_multicaractere_parcial_nao_casa():
    assert filter_by_prefix(['ab', 'abc', 'abd'], 'abc') == ['abc']


def test_r1_strings_com_caracteres_unicode():
    assert filter_by_prefix(['ção', 'casa', 'çó'], 'ç') == ['ção', 'çó']


def test_r1_strings_com_espacos_e_simbolos():
    assert filter_by_prefix([' a', 'a ', '-a', 'a'], ' ') == [' a']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    filter_by_prefix(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_retorno_e_do_tipo_lista_de_strings():
    resultado = filter_by_prefix(['abc', 'ab'], 'a')
    assert isinstance(resultado, list)
    assert all(isinstance(s, str) for s in resultado)


def test_r1_lista_com_um_elemento_que_casa():
    assert filter_by_prefix(['abc'], 'a') == ['abc']


def test_r1_lista_com_um_elemento_que_nao_casa():
    assert filter_by_prefix(['abc'], 'b') == []


# Entradas inválidas: o código atual não faz validação explícita.
# A propagação de erros do Python (TypeError) é o comportamento atual.


def test_r1_strings_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_r1_prefixo_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_elemento_nao_string_levanta_attribute_error():
    # int não possui o método startswith
    with pytest.raises(AttributeError):
        filter_by_prefix(['abc', 123], 'a')


def test_r1_prefixo_nao_string_com_lista_nao_vazia_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], 1)
