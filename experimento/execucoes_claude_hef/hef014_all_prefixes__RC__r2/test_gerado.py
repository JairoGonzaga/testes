import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos, do menor para o maior, da string de entrada.


def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_vazia_retorna_lista_vazia():
    # Caminho em que o laço não executa nenhuma iteração.
    assert all_prefixes('') == []


def test_r1_um_caractere_retorna_somente_ele_mesmo():
    # Valor-limite inferior não vazio: laço executa uma vez.
    assert all_prefixes('a') == ['a']


def test_r1_dois_caracteres_limite_do_laco():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_ordem_do_menor_para_o_maior():
    resultado = all_prefixes('hello')
    assert resultado == ['h', 'he', 'hel', 'hell', 'hello']
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    entrada = 'abcdefgh'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_ultimo_elemento_e_a_propria_string():
    entrada = 'python'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    entrada = 'python'
    assert all_prefixes(entrada)[0] == entrada[0]


def test_r1_cada_prefixo_e_inicio_da_string_original():
    entrada = 'regressao'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_cada_prefixo_cresce_exatamente_um_caractere():
    entrada = 'teste'
    resultado = all_prefixes(entrada)
    for i, prefixo in enumerate(resultado):
        assert len(prefixo) == i + 1


def test_r1_caracteres_repetidos_sao_preservados():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_espacos_sao_tratados_como_caracteres():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_caracteres_unicode():
    assert all_prefixes('çã') == ['ç', 'çã']


def test_r1_string_com_apenas_espacos():
    assert all_prefixes('  ') == [' ', '  ']


def test_r1_retorno_e_lista():
    resultado = all_prefixes('abc')
    assert isinstance(resultado, list)


def test_r1_elementos_do_retorno_sao_strings():
    for prefixo in all_prefixes('abc'):
        assert isinstance(prefixo, str)


def test_r1_nao_altera_a_string_de_entrada():
    entrada = 'abc'
    all_prefixes(entrada)
    assert entrada == 'abc'


def test_r1_chamadas_sucessivas_sao_independentes():
    # Garante que não há estado compartilhado entre chamadas.
    assert all_prefixes('ab') == ['a', 'ab']
    assert all_prefixes('xy') == ['x', 'xy']
    assert all_prefixes('ab') == ['a', 'ab']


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
def test_r1_parametrizado_valores_de_fronteira(entrada, esperado):
    assert all_prefixes(entrada) == esperado


