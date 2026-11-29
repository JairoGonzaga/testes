import pytest

from alvo import sort_numbers


# R1 — Entrada: string delimitada por espaços com numerais de 'zero' a 'nine'.
# Saída: a mesma string com os números ordenados do menor para o maior.


def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_de_zero_a_nove():
    entrada = 'nine eight seven six five four three two one zero'
    esperado = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == esperado


def test_r1_palavras_ja_ordenadas_permanecem_iguais():
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_r1_um_unico_numero_retorna_o_proprio_numero():
    assert sort_numbers('five') == 'five'


def test_r1_zero_e_menor_limite_inferior():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_nove_e_maior_limite_superior():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_palavras_repetidas_sao_mantidas_e_ordenadas():
    assert sort_numbers('two nine two zero') == 'zero two two nine'


def test_r1_todas_as_palavras_iguais():
    assert sort_numbers('four four four') == 'four four four'


def test_r1_ordena_ignorando_ordem_original_com_todos_os_digitos_distintos():
    assert sort_numbers('five three nine one seven zero two six four eight') == \
        'zero one two three four five six seven eight nine'


def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''
