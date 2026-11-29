import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos da string de entrada,
# do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    # R1: exemplo explícito da docstring
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    # R1: fronteira — um único caractere gera apenas ele mesmo
    assert all_prefixes('a') == ['a']


def test_r1_string_vazia_retorna_lista_vazia():
    # R1: fronteira — string vazia não possui prefixos não vazios
    assert all_prefixes('') == []


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    # R1: a ordenação deve ser crescente em comprimento
    resultado = all_prefixes('hello')
    assert resultado == ['h', 'he', 'hel', 'hell', 'hello']
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)


def test_r1_quantidade_de_prefixos_igual_ao_comprimento():
    # R1: uma string de n caracteres produz n prefixos
    texto = 'python'
    assert len(all_prefixes(texto)) == len(texto)


def test_r1_ultimo_prefixo_é_a_propria_string():
    # R1: o prefixo mais longo é a própria string de entrada
    texto = 'pytest'
    assert all_prefixes(texto)[-1] == texto


def test_r1_cada_prefixo_é_inicio_da_string():
    # R1: todo elemento retornado deve ser prefixo da entrada
    texto = 'abcd'
    for prefixo in all_prefixes(texto):
        assert texto.startswith(prefixo)


def test_r1_caracteres_repetidos():
    # R1: repetições de caracteres não alteram a regra de prefixos
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_espacos_e_caracteres_especiais_são_tratados_como_caracteres():
    # R1: espaços e símbolos fazem parte da string e geram prefixos
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_retorna_lista():
    # R1: o tipo de retorno é List[str]
    resultado = all_prefixes('xy')
    assert isinstance(resultado, list)
    assert all(isinstance(p, str) for p in resultado)
