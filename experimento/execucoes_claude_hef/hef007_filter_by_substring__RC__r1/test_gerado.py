import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring fornecida.


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_vazia():
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring_retorna_todas():
    entrada = ['banana', 'bandeira', 'cabana']
    assert filter_by_substring(entrada, 'ban') == ['banana', 'bandeira', 'cabana']


def test_r1_preserva_ordem_original():
    entrada = ['zaz', 'a', 'ba', 'xa']
    assert filter_by_substring(entrada, 'a') == ['zaz', 'a', 'ba', 'xa']


def test_r1_preserva_duplicatas():
    entrada = ['abc', 'xyz', 'abc', 'abc']
    assert filter_by_substring(entrada, 'ab') == ['abc', 'abc', 'abc']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia
    entrada = ['abc', '', 'x']
    assert filter_by_substring(entrada, '') == ['abc', '', 'x']


def test_r1_lista_com_uma_string_que_contem():
    assert filter_by_substring(['hello'], 'ell') == ['hello']


def test_r1_lista_com_uma_string_que_nao_contem():
    assert filter_by_substring(['hello'], 'xyz') == []


def test_r1_correspondencia_e_sensivel_a_maiusculas():
    assert filter_by_substring(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_r1_substring_no_inicio_da_string():
    assert filter_by_substring(['abcdef', 'xabc'], 'abc') == ['abcdef', 'xabc']


def test_r1_substring_no_fim_da_string():
    assert filter_by_substring(['xyzabc', 'abcx'], 'abc') == ['xyzabc', 'abcx']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abcd'], 'abc') == ['abc', 'abcd']


def test_r1_substring_maior_que_a_string_nao_casa():
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_r1_substring_com_caracteres_especiais_literais():
    entrada = ['a.b', 'axb', 'a*b']
    assert filter_by_substring(entrada, '.') == ['a.b']
    assert filter_by_substring(entrada, '*') == ['a*b']


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    assert filter_by_substring([''], 'a') == []
    assert filter_by_substring([''], '') == ['']


def test_r1_substring_com_espacos():
    assert filter_by_substring(['a b', 'ab'], ' ') == ['a b']


def test_r1_unicode_e_acentos():
    assert filter_by_substring(['ação', 'acao', 'José'], 'ç') == ['ação']
    assert filter_by_substring(['ação', 'José'], 'é') == ['José']


def test_r1_retorna_nova_lista_nao_a_original():
    entrada = ['abc', 'xyz']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado == ['abc']
    assert resultado is not entrada
    assert entrada == ['abc', 'xyz']


def test_r1_tipo_de_retorno_e_lista():
    assert isinstance(filter_by_substring(['a'], 'a'), list)
    assert isinstance(filter_by_substring([], 'a'), list)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bacd', 'cde', 'array']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


def test_r1_substring_de_um_caractere_em_varias_posicoes():
    entrada = ['a', 'ba', 'bb', 'aa']
    assert filter_by_substring(entrada, 'a') == ['a', 'ba', 'aa']


@pytest.mark.parametrize(
    "entrada, substring, esperado",
    [
        ([], 'a', []),
        (['abc'], 'a', ['abc']),
        (['abc'], 'z', []),
        (['abc', 'def'], '', ['abc', 'def']),
        (['ab', 'ba', 'cc'], 'b', ['ab', 'ba']),
    ],
)
def test_r1_parametrizado_casos_basicos(entrada, substring, esperado):
    assert filter_by_substring(entrada, substring) == esperado


# Entradas inválidas: o código atual não valida tipos, então o comportamento
# fixado é a propagação natural do erro do Python.


def test_r1_entrada_invalida_lista_com_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 123], 'a')


def test_r1_substring_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_strings_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')
