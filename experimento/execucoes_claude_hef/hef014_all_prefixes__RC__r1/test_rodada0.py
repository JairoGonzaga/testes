import pytest
from alvo import all_prefixes


# R1 — Retorna todos os prefixos do mais curto ao mais longo da string de entrada


def test_r1_exemplo_da_docstring_abc():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere_retorna_lista_com_ele_mesmo():
    assert all_prefixes('a') == ['a']


def test_r1_string_vazia_retorna_lista_vazia():
    assert all_prefixes('') == []


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_string_com_quatro_caracteres():
    assert all_prefixes('abcd') == ['a', 'ab', 'abc', 'abcd']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('hello')
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)
    assert comprimentos == [1, 2, 3, 4, 5]


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    entrada = 'python'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_ultimo_elemento_e_a_string_original():
    entrada = 'pytest'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    assert all_prefixes('xyz')[0] == 'x'


def test_r1_cada_prefixo_e_inicio_da_string_original():
    entrada = 'regressao'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_cada_prefixo_cresce_exatamente_um_caractere():
    resultado = all_prefixes('abcdef')
    for i in range(1, len(resultado)):
        assert len(resultado[i]) == len(resultado[i - 1]) + 1


def test_r1_caracteres_repetidos_sao_preservados():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_espacos_sao_tratados_como_caracteres():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_caracteres_unicode():
    assert all_prefixes('áé') == ['á', 'áé']


def test_r1_string_com_digitos_e_simbolos():
    assert all_prefixes('1!') == ['1', '1!']


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(all_prefixes('abc'), list)


def test_r1_elementos_do_retorno_sao_strings():
    for prefixo in all_prefixes('abc'):
        assert isinstance(prefixo, str)


def test_r1_nao_modifica_a_string_de_entrada():
    entrada = 'abc'
    all_prefixes(entrada)
    assert entrada == 'abc'


def test_r1_chamadas_sucessivas_sao_independentes():
    primeira = all_prefixes('ab')
    segunda = all_prefixes('xyz')
    assert primeira == ['a', 'ab']
    assert segunda == ['x', 'xy', 'xyz']


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', []),
        ('a', ['a']),
        ('ab', ['a', 'ab']),
        ('abc', ['a', 'ab', 'abc']),
        ('abcd', ['a', 'ab', 'abc', 'abcd']),
    ],
)
def test_r1_parametrizado_limites_de_tamanho(entrada, esperado):
    assert all_prefixes(entrada) == esperado
