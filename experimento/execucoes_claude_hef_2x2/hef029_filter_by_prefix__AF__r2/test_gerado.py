import pytest
from alvo import filter_by_prefix


# R1 — Filtrar lista de strings mantendo apenas as que começam com o prefixo.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: entrada vazia produz saída vazia.
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring_filtra_por_prefixo_a():
    # Exemplo da docstring: apenas 'abc' e 'array' começam com 'a'.
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_lista_vazia():
    assert filter_by_prefix(['bcd', 'cde', 'xyz'], 'a') == []


def test_r1_todas_as_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'abd', 'ab'], 'ab') == ['abc', 'abd', 'ab']


def test_r1_preserva_ordem_original_das_strings():
    entrada = ['array', 'abc', 'ax', 'bcd', 'a']
    assert filter_by_prefix(entrada, 'a') == ['array', 'abc', 'ax', 'a']


def test_r1_prefixo_so_e_considerado_no_inicio_da_string():
    # 'a' aparece no meio de 'bad' e no fim de 'bca', mas não no início.
    assert filter_by_prefix(['bad', 'bca', 'abc'], 'a') == ['abc']


def test_r1_diferenciacao_de_maiusculas_e_minusculas():
    # Comparação de prefixo é textual; 'A' não é igual a 'a'.
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_r1_prefixo_igual_a_string_inteira_inclui_a_string():
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_string_mais_curta_que_prefixo_nao_e_incluida():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_string_vazia_na_lista_com_prefixo_nao_vazio_nao_e_incluida():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_r1_prefixo_vazio_inclui_todas_as_strings():
    # Prefixo vazio é prefixo de qualquer string.
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_lista_vazia_com_prefixo_vazio_retorna_lista_vazia():
    assert filter_by_prefix([], '') == []


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    filter_by_prefix(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc', 'array']
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)
