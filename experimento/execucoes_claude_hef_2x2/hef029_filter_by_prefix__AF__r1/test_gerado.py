import pytest
from alvo import filter_by_prefix


# R1 — Filtrar a lista de strings mantendo apenas as que começam com o prefixo dado.

def test_r1_lista_vazia_retorna_lista_vazia():
    # R1: exemplo da docstring — entrada vazia
    assert filter_by_prefix([], 'a') == []


def test_r1_filtra_strings_que_comecam_com_prefixo():
    # R1: exemplo da docstring
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_preserva_ordem_original_das_strings():
    # R1: o resultado mantém a ordem da lista de entrada
    assert filter_by_prefix(['array', 'abc', 'ab'], 'a') == ['array', 'abc', 'ab']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_lista_vazia():
    # R1: quando nenhuma string atende ao prefixo, o resultado é vazio
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_r1_todas_as_strings_comecam_com_prefixo():
    # R1: quando todas atendem ao prefixo, todas são retornadas
    assert filter_by_prefix(['abc', 'ab', 'a'], 'a') == ['abc', 'ab', 'a']


def test_r1_prefixo_deve_corresponder_ao_inicio_nao_ao_meio():
    # R1: a verificação é de início de string, não de presença no meio
    assert filter_by_prefix(['bab', 'cab'], 'a') == []


def test_r1_string_igual_ao_prefixo_e_incluida():
    # R1 (valor-limite): uma string igual ao prefixo começa com o prefixo
    assert filter_by_prefix(['a', 'ab', 'b'], 'a') == ['a', 'ab']


def test_r1_string_mais_curta_que_prefixo_nao_e_incluida():
    # R1 (valor-limite): string menor que o prefixo não pode começar com ele
    assert filter_by_prefix(['a', 'b'], 'ab') == []


def test_r1_comparacao_diferencia_maiusculas_de_minusculas():
    # R1: a comparação de prefixo é a de início literal de string
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_r1_prefixo_vazio_inclui_todas_as_strings():
    # R1 (valor-limite): toda string começa com o prefixo vazio
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_strings_vazias_na_entrada_so_passam_com_prefixo_vazio():
    # R1 (valor-limite): string vazia só começa com o prefixo vazio
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_r1_retorna_nova_lista_e_nao_altera_a_entrada():
    # R1: o resultado é uma lista filtrada; a entrada permanece intacta
    entrada = ['abc', 'bcd', 'array']
    copia = list(entrada)
    resultado = filter_by_prefix(entrada, 'a')
    assert resultado == ['abc', 'array']
    assert entrada == copia
