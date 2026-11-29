import pytest
from alvo import filter_by_prefix


# R1 — Filtrar lista de strings pelas que começam com o prefixo dado.

def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazia():
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_r1_todas_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'abd', 'ab'], 'a') == ['abc', 'abd', 'ab']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    entrada = ['abc', 'bcd', '']
    assert filter_by_prefix(entrada, '') == ['abc', 'bcd', '']


def test_r1_string_igual_ao_prefixo_e_incluida():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefixo_maior_que_string_nao_inclui_essa_string():
    assert filter_by_prefix(['ab', 'abc'], 'abcd') == []


def test_r1_comparacao_sensivel_a_maiusculas():
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_preserva_ordem_original():
    entrada = ['arvore', 'bola', 'ar', 'apple', 'a']
    assert filter_by_prefix(entrada, 'a') == ['arvore', 'ar', 'apple', 'a']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['ab', 'ab', 'b'], 'a') == ['ab', 'ab']


def test_r1_prefixo_multicaractere():
    assert filter_by_prefix(['abc', 'abd', 'acb'], 'ab') == ['abc', 'abd']


def test_r1_prefixo_nao_e_substring_no_meio():
    assert filter_by_prefix(['xabc', 'abc'], 'abc') == ['abc']


def test_r1_strings_com_espacos_e_caracteres_especiais():
    entrada = [' a', 'a b', 'a-b', 'a.b']
    assert filter_by_prefix(entrada, 'a') == ['a b', 'a-b', 'a.b']
    assert filter_by_prefix(entrada, ' ') == [' a']


def test_r1_string_vazia_na_lista_so_casa_com_prefixo_vazio():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
    assert filter_by_prefix(['', 'a'], '') == ['', 'a']


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = ['abc', 'bcd']
    original = list(entrada)
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado == ['abc']
    assert entrada == original
    assert resultado is not entrada


def test_r1_retorna_lista_do_tipo_list():
    assert isinstance(filter_by_prefix(['abc'], 'a'), list)
    assert isinstance(filter_by_prefix([], 'a'), list)


def test_r1_caracteres_unicode():
    assert filter_by_prefix(['ção', 'açaí', 'casa'], 'ç') == ['ção']
    assert filter_by_prefix(['éclair', 'eclair'], 'é') == ['éclair']


# Entradas inválidas: o código atual não as trata explicitamente.
# Fixa-se o comportamento atual (propagação de exceção do próprio Python).

def test_r1_strings_nao_string_levanta_attributeerror():
    with pytest.raises(AttributeError):
        filter_by_prefix([1, 2, 3], 'a')


def test_r1_prefixo_nao_string_com_lista_vazia_retorna_vazia():
    assert filter_by_prefix([], None) == []


def test_r1_prefixo_nao_string_com_itens_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')
