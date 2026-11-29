import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos da string de entrada,
# do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    # Caso do exemplo literal da docstring
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    # Fronteira: entrada de tamanho mínimo não vazio
    assert all_prefixes('x') == ['x']


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('hello')
    assert resultado == ['h', 'he', 'hel', 'hell', 'hello']
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    entrada = 'abcdef'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_ultimo_elemento_e_a_propria_string():
    entrada = 'python'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    entrada = 'python'
    assert all_prefixes(entrada)[0] == entrada[0]


def test_r1_cada_prefixo_e_inicio_da_string_original():
    entrada = 'teste'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_string_vazia_retorna_lista_vazia():
    # Fronteira: string vazia não possui prefixos não vazios
    assert all_prefixes('') == []


def test_r1_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_caracteres_especiais_e_espacos():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_retorna_lista():
    assert isinstance(all_prefixes('abc'), list)
