import pytest
from alvo import filter_by_prefix


# R1 — Filtrar lista de strings pelas que começam com o prefixo dado.


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazio():
    assert filter_by_prefix(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_strings_comecam_com_prefixo():
    assert filter_by_prefix(['apple', 'apricot', 'avocado'], 'a') == ['apple', 'apricot', 'avocado']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['array', 'abc', 'ant'], 'a') == ['array', 'abc', 'ant']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['abc', 'bcd', 'abc'], 'a') == ['abc', 'abc']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_prefixo_vazio_com_lista_vazia():
    assert filter_by_prefix([], '') == []


def test_r1_string_igual_ao_prefixo_e_incluida():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefixo_maior_que_string_nao_inclui():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_string_vazia_nao_comeca_com_prefixo_nao_vazio():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_r1_comparacao_sensivel_a_maiusculas():
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_prefixo_no_meio_da_string_nao_conta():
    assert filter_by_prefix(['banana', 'bandana'], 'an') == []


def test_r1_prefixo_com_multiplos_caracteres():
    assert filter_by_prefix(['abcd', 'abx', 'bcd'], 'ab') == ['abcd', 'abx']


def test_r1_strings_com_caracteres_unicode():
    assert filter_by_prefix(['éclair', 'eclair', 'ábc'], 'é') == ['éclair']


def test_r1_strings_com_espacos_e_simbolos():
    assert filter_by_prefix([' a', 'a ', '#a'], ' ') == [' a']


def test_r1_nao_modifica_lista_original():
    entrada = ['abc', 'bcd']
    copia = list(entrada)
    filter_by_prefix(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_prefixo_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_r1_elemento_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        filter_by_prefix(['abc', 123], 'a')
