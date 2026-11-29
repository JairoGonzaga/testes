import pytest
from alvo import all_prefixes


# R1 - Retorna a lista de todos os prefixos, do mais curto ao mais longo,
#      da string de entrada.


def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    assert all_prefixes('a') == ['a']


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('hello')
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)
    assert comprimentos == [1, 2, 3, 4, 5]


def test_r1_cada_prefixo_e_inicio_da_string_original():
    s = 'python'
    resultado = all_prefixes(s)
    for i, prefixo in enumerate(resultado):
        assert prefixo == s[:i + 1]
        assert s.startswith(prefixo)


def test_r1_ultimo_elemento_e_a_string_completa():
    assert all_prefixes('teste')[-1] == 'teste'


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    assert all_prefixes('teste')[0] == 't'


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    s = 'abcdefgh'
    assert len(all_prefixes(s)) == len(s)


def test_r1_string_vazia_retorna_lista_vazia():
    # Limite inferior: laço não executa, retorno é lista vazia.
    assert all_prefixes('') == []


def test_r1_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_caracteres_especiais_e_espacos():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_caracteres_unicode():
    assert all_prefixes('çã') == ['ç', 'çã']


def test_r1_retorno_e_lista():
    resultado = all_prefixes('abc')
    assert isinstance(resultado, list)
    assert all(isinstance(p, str) for p in resultado)


def test_r1_nova_lista_a_cada_chamada():
    primeira = all_prefixes('abc')
    segunda = all_prefixes('abc')
    assert primeira == segunda
    assert primeira is not segunda


def test_r1_nao_modifica_a_entrada():
    s = 'abc'
    all_prefixes(s)
    assert s == 'abc'


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', []),
        ('x', ['x']),
        ('xy', ['x', 'xy']),
        ('abc', ['a', 'ab', 'abc']),
        ('abcd', ['a', 'ab', 'abc', 'abcd']),
    ],
)
def test_r1_parametrizado_casos_basicos(entrada, esperado):
    assert all_prefixes(entrada) == esperado
