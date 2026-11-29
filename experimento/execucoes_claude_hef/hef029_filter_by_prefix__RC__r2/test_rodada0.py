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
    assert filter_by_prefix(['ab', 'abc', 'abcd'], 'a') == ['ab', 'abc', 'abcd']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['array', 'abc', 'apple'], 'a') == ['array', 'abc', 'apple']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['abc', 'abc', 'bcd'], 'a') == ['abc', 'abc']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_lista_vazia_com_prefixo_vazio():
    assert filter_by_prefix([], '') == []


def test_r1_string_igual_ao_prefixo_e_incluida():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefixo_maior_que_string_nao_e_incluido():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_string_vazia_com_prefixo_nao_vazio_e_excluida():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_r1_diferenciacao_de_maiusculas_e_minusculas():
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'A') == ['Abc', 'ABC']


def test_r1_prefixo_no_meio_da_string_nao_e_incluido():
    assert filter_by_prefix(['xabc', 'abcx'], 'abc') == ['abcx']


def test_r1_prefixo_multicaractere():
    assert filter_by_prefix(['abc', 'abd', 'bcd', 'ab'], 'ab') == ['abc', 'abd', 'ab']




def test_r1_strings_com_espacos_e_simbolos():
    assert filter_by_prefix([' abc', 'abc', '#abc'], ' ') == [' abc']


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado == ['abc', 'array']
    assert entrada == copia
    assert resultado is not entrada


def test_r1_tipo_de_retorno_e_lista():
    assert isinstance(filter_by_prefix(['abc'], 'a'), list)
    assert isinstance(filter_by_prefix([], 'a'), list)


def test_r1_entrada_nao_lista_levanta_erro_de_tipo_ao_iterar():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_r1_prefixo_none_levanta_erro():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_elemento_nao_string_levanta_erro():
    with pytest.raises(AttributeError):
        filter_by_prefix(['abc', 123], 'a')
