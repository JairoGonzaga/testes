import pytest
from alvo import filter_by_prefix


# R1 — Filtra a lista mantendo apenas strings que começam com o prefixo.

def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazia():
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_r1_todas_as_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'ab', 'a'], 'a') == ['abc', 'ab', 'a']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['array', 'abc', 'ab'], 'a') == ['array', 'abc', 'ab']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['abc', 'abc', 'bcd'], 'a') == ['abc', 'abc']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    # startswith('') é sempre True
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_lista_vazia_com_prefixo_vazio():
    assert filter_by_prefix([], '') == []


def test_r1_string_vazia_na_lista_so_passa_com_prefixo_vazio():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
    assert filter_by_prefix(['', 'a'], '') == ['', 'a']


def test_r1_prefixo_igual_a_string_inteira_inclui_a_string():
    assert filter_by_prefix(['abc', 'abcd'], 'abc') == ['abc', 'abcd']


def test_r1_prefixo_mais_longo_que_a_string_exclui_a_string():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_prefixo_no_meio_da_string_nao_casa():
    assert filter_by_prefix(['xabc', 'abcx'], 'abc') == ['abcx']


def test_r1_prefixo_multicaractere():
    assert filter_by_prefix(['ab', 'abc', 'b', 'ba'], 'ab') == ['ab', 'abc']




def test_r1_espacos_sao_caracteres_comuns():
    assert filter_by_prefix([' a', 'a', 'a '], 'a') == ['a', 'a ']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    filter_by_prefix(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado is not entrada
    assert resultado == ['abc']


def test_r1_tipo_de_retorno_e_lista():
    assert isinstance(filter_by_prefix(['abc'], 'a'), list)
    assert isinstance(filter_by_prefix([], 'a'), list)


def test_r1_prefixo_nao_string_levanta_erro():
    # Comportamento atual: startswith rejeita tipos não-str como prefixo
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_item_nao_string_levanta_erro():
    # Comportamento atual: x.startswith falha para itens sem o método
    with pytest.raises(AttributeError):
        filter_by_prefix([123, 'abc'], 'a')


def test_r1_lista_none_levanta_erro():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')
