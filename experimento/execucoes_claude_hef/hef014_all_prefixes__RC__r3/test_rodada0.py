import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos, do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('abcd')
    assert resultado == ['a', 'ab', 'abc', 'abcd']
    tamanhos = [len(p) for p in resultado]
    assert tamanhos == sorted(tamanhos)


def test_r1_cada_prefixo_e_inicio_da_string_original():
    s = 'python'
    for prefixo in all_prefixes(s):
        assert s.startswith(prefixo)


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    s = 'hello'
    assert len(all_prefixes(s)) == len(s)


def test_r1_ultimo_prefixo_e_a_propria_string():
    s = 'regressao'
    assert all_prefixes(s)[-1] == s


def test_r1_primeiro_prefixo_e_o_primeiro_caractere():
    assert all_prefixes('xyz')[0] == 'x'


# Valores-limite do laço (range(len(string)))

def test_r1_string_vazia_retorna_lista_vazia():
    # Laço range(0) não executa: retorno é lista vazia.
    assert all_prefixes('') == []


def test_r1_string_com_um_caractere():
    # Limite inferior não vazio: exatamente um prefixo, a própria string.
    assert all_prefixes('a') == ['a']


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_string_com_tres_caracteres_exemplo_canonico():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


# Caracteres especiais e entradas não alfabéticas (o código trata como texto)

def test_r1_espacos_sao_tratados_como_caracteres():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_digitos_sao_tratados_como_caracteres():
    assert all_prefixes('123') == ['1', '12', '123']


def test_r1_caracteres_unicode():
    assert all_prefixes('áé') == ['á', 'áé']


def test_r1_string_com_caractere_repetido():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


# Entradas inválidas: o código não valida o tipo; a falha vem do Python.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        all_prefixes(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        all_prefixes(123)


def test_r1_entrada_lista_nao_levanta_erro_e_retorna_prefixos_de_elementos():
    # Comportamento atual: len() e fatiamento funcionam em listas.
    assert all_prefixes(['a', 'b']) == [['a'], ['a', 'b']]
