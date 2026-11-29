import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring.

def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_vazia():
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring_retorna_todas():
    entrada = ['a', 'ba', 'aa']
    assert filter_by_substring(entrada, 'a') == ['a', 'ba', 'aa']


def test_r1_preserva_ordem_original():
    assert filter_by_substring(['xa', 'ya', 'za'], 'a') == ['xa', 'ya', 'za']
    assert filter_by_substring(['za', 'ya', 'xa'], 'a') == ['za', 'ya', 'xa']


def test_r1_preserva_duplicatas():
    assert filter_by_substring(['abc', 'abc', 'xyz'], 'a') == ['abc', 'abc']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    assert filter_by_substring(['', 'a'], 'a') == ['a']
    assert filter_by_substring(['', 'a'], '') == ['', 'a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_maior_que_a_string_nao_casa():
    assert filter_by_substring(['ab', 'a'], 'abc') == []


def test_r1_substring_no_inicio_meio_e_fim():
    entrada = ['abcx', 'xabc', 'xabcx', 'xyz']
    assert filter_by_substring(entrada, 'abc') == ['abcx', 'xabc', 'xabcx']


def test_r1_comparacao_e_case_sensitive():
    assert filter_by_substring(['ABC', 'abc'], 'a') == ['abc']
    assert filter_by_substring(['ABC', 'abc'], 'A') == ['ABC']


def test_r1_substring_com_multiplos_caracteres_parcial_nao_casa():
    assert filter_by_substring(['ab', 'abc', 'bc'], 'ab') == ['ab', 'abc']


def test_r1_caracteres_especiais_tratados_literalmente():
    assert filter_by_substring(['a.b', 'axb'], '.') == ['a.b']
    assert filter_by_substring(['a*b', 'ab'], '*') == ['a*b']


def test_r1_unicode_e_acentos():
    assert filter_by_substring(['ação', 'casa', 'pão'], 'ç') == ['ação']
    assert filter_by_substring(['ação', 'casa'], 'ã') == ['ação']


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'xyz']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_entrada_nao_lista_levanta_erro_ou_iterável():
    # Caminho de entrada inválida: None não é iterável
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_substring_none_levanta_type_error():
    # 'in' com None como substring em str levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_elemento_nao_string_levanta_type_error():
    # 'a' in 1 levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 1], 'a')


def test_r1_tupla_como_entrada_funciona():
    # Qualquer iterável é aceito pela compreensão
    assert filter_by_substring(('abc', 'xyz'), 'a') == ['abc']
