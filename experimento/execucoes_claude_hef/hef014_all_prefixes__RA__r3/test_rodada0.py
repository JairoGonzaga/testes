import pytest
from alvo import all_prefixes


# R1 — Retorna todos os prefixos do mais curto ao mais longo da string de entrada.


def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_vazia_retorna_lista_vazia():
    assert all_prefixes('') == []


def test_r1_um_caractere_retorna_lista_com_ele_mesmo():
    assert all_prefixes('a') == ['a']


def test_r1_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    entrada = 'abcdef'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_prefixos_ordenados_do_menor_para_o_maior():
    resultado = all_prefixes('hello')
    assert resultado == ['h', 'he', 'hel', 'hell', 'hello']
    assert [len(p) for p in resultado] == [1, 2, 3, 4, 5]


def test_r1_cada_prefixo_e_inicio_da_string_original():
    entrada = 'python'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_ultimo_elemento_e_a_propria_string():
    entrada = 'teste'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_primeiro_elemento_e_primeiro_caractere():
    assert all_prefixes('xyz')[0] == 'x'


def test_r1_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_caracteres_especiais_e_espacos():
    assert all_prefixes('a b!') == ['a', 'a ', 'a b', 'a b!']


def test_r1_unicode():
    assert all_prefixes('áé') == ['á', 'áé']


def test_r1_retorna_lista_nao_tupla():
    resultado = all_prefixes('abc')
    assert isinstance(resultado, list)


def test_r1_elementos_sao_strings():
    for prefixo in all_prefixes('abc'):
        assert isinstance(prefixo, str)


def test_r1_nova_lista_a_cada_chamada():
    a = all_prefixes('abc')
    b = all_prefixes('abc')
    assert a == b
    assert a is not b


def test_r1_nao_modifica_a_entrada():
    entrada = 'abc'
    all_prefixes(entrada)
    assert entrada == 'abc'


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', []),
        ('a', ['a']),
        ('ab', ['a', 'ab']),
        ('abc', ['a', 'ab', 'abc']),
        ('1234', ['1', '12', '123', '1234']),
    ],
)
def test_r1_parametrizado_casos_limite_e_tipicos(entrada, esperado):
    assert all_prefixes(entrada) == esperado


def test_r1_entrada_nao_string_levanta_erro_ou_comportamento_atual():
    # Comportamento atual: len() e fatiamento em int levantam TypeError.
    with pytest.raises(TypeError):
        all_prefixes(123)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        all_prefixes(None)
