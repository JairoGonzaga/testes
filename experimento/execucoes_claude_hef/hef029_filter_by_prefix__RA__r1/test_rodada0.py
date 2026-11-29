import pytest
from alvo import filter_by_prefix


# R1 — Filtra a lista mantendo apenas as strings que começam com o prefixo.

def test_r1_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia retorna lista vazia
    assert filter_by_prefix([], 'a') == []


def test_r1_docstring_exemplo_principal():
    # Exemplo da docstring
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo():
    assert filter_by_prefix(['bcd', 'cde', 'xyz'], 'a') == []


def test_r1_todas_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'array', 'a'], 'a') == ['abc', 'array', 'a']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['array', 'abc', 'bcd', 'ab'], 'a') == ['array', 'abc', 'ab']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['abc', 'abc', 'bcd'], 'a') == ['abc', 'abc']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    # startswith('') é True para qualquer string
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_string_vazia_na_lista_com_prefixo_nao_vazio():
    # '' não começa com 'a'
    assert filter_by_prefix(['', 'a', 'ab'], 'a') == ['a', 'ab']


def test_r1_string_vazia_na_lista_com_prefixo_vazio():
    assert filter_by_prefix([''], '') == ['']


def test_r1_prefixo_igual_a_string_inteira():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefixo_maior_que_a_string():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_diferenca_maiusculas_minusculas():
    # startswith é sensível a caixa
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'A') == ['Abc', 'ABC']


def test_r1_prefixo_multicaractere():
    assert filter_by_prefix(['array', 'arc', 'abc', 'arrow'], 'arr') == ['array', 'arrow']


def test_r1_prefixo_nao_casa_no_meio_da_string():
    assert filter_by_prefix(['banana', 'cabana'], 'ana') == []


def test_r1_caracteres_unicode():
    assert filter_by_prefix(['ação', 'árvore', 'casa'], 'a') == ['ação']
    assert filter_by_prefix(['ação', 'árvore', 'casa'], 'á') == ['árvore']


def test_r1_espacos_sao_caracteres_comuns():
    assert filter_by_prefix([' a', 'a ', 'a'], ' ') == [' a']
    assert filter_by_prefix([' a', 'a ', 'a'], 'a ') == ['a ']


def test_r1_lista_com_um_elemento_que_casa():
    assert filter_by_prefix(['abc'], 'a') == ['abc']


def test_r1_lista_com_um_elemento_que_nao_casa():
    assert filter_by_prefix(['bcd'], 'a') == []


def test_r1_nao_modifica_lista_original():
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    filter_by_prefix(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_tipo_de_retorno_lista_vazia_quando_nada_casa():
    resultado = filter_by_prefix(['xyz'], 'a')
    assert isinstance(resultado, list)
    assert resultado == []


@pytest.mark.parametrize(
    "strings, prefix, esperado",
    [
        ([], 'a', []),
        (['abc', 'bcd', 'cde', 'array'], 'a', ['abc', 'array']),
        (['abc', 'bcd', 'cde', 'array'], 'b', ['bcd']),
        (['abc', 'bcd', 'cde', 'array'], 'z', []),
        (['a', 'aa', 'aaa'], 'aa', ['aa', 'aaa']),
    ],
)
def test_r1_parametrizado(strings, prefix, esperado):
    assert filter_by_prefix(strings, prefix) == esperado
