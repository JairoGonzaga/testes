import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos da string de entrada,
# do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('abcd')
    assert resultado == sorted(resultado, key=len)
    assert [len(p) for p in resultado] == [1, 2, 3, 4]


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    assert all_prefixes('xyz')[0] == 'x'


def test_r1_ultimo_elemento_e_a_string_completa():
    assert all_prefixes('xyz')[-1] == 'xyz'


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    entrada = 'hello'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_cada_prefixo_e_inicio_da_string_original():
    entrada = 'python'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_string_com_um_unico_caractere():
    # Valor-limite: menor entrada não vazia
    assert all_prefixes('a') == ['a']


def test_r1_string_vazia_retorna_lista_vazia():
    # Valor-limite: entrada vazia (sem prefixos não vazios)
    assert all_prefixes('') == []


def test_r1_preserva_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_preserva_espacos_e_caracteres_especiais():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']
