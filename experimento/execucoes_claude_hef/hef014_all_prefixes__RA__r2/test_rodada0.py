import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos, do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    # Valor-limite inferior do laço: um único prefixo.
    assert all_prefixes('a') == ['a']


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('hello')
    assert resultado == ['h', 'he', 'hel', 'hell', 'hello']
    tamanhos = [len(p) for p in resultado]
    assert tamanhos == sorted(tamanhos)


def test_r1_ultimo_elemento_e_a_string_completa():
    entrada = 'python'
    resultado = all_prefixes(entrada)
    assert resultado[-1] == entrada
    assert len(resultado) == len(entrada)


def test_r1_cada_prefixo_e_inicio_da_entrada():
    entrada = 'teste'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_string_vazia_retorna_lista_vazia():
    # Valor-limite: laço executa zero vezes.
    assert all_prefixes('') == []


def test_r1_retorno_e_lista():
    resultado = all_prefixes('xyz')
    assert isinstance(resultado, list)


def test_r1_elementos_sao_strings():
    for prefixo in all_prefixes('xyz'):
        assert isinstance(prefixo, str)


def test_r1_nao_altera_a_entrada():
    entrada = 'abc'
    all_prefixes(entrada)
    assert entrada == 'abc'


def test_r1_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_espacos_sao_tratados_como_caracteres():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_caracteres_unicode():
    assert all_prefixes('áé') == ['á', 'áé']


def test_r1_nao_retorna_prefixo_vazio():
    assert '' not in all_prefixes('abc')


def test_r1_quantidade_de_prefixos_igual_ao_tamanho():
    for tamanho in range(0, 10):
        entrada = 'x' * tamanho
        assert len(all_prefixes(entrada)) == tamanho


def test_r1_entrada_invalida_none_levanta_erro():
    # O código atual não trata None: len(None) lança TypeError.
    with pytest.raises(TypeError):
        all_prefixes(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    # O código atual não trata inteiros: len(123) lança TypeError.
    with pytest.raises(TypeError):
        all_prefixes(123)
