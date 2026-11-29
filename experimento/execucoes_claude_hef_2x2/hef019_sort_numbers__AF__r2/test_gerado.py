import pytest

from alvo import sort_numbers


# R1 — Entrada: string delimitada por espaços com números por extenso de 'zero' a 'nine'.
# Saída: string com os números ordenados do menor para o maior.

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordena_todos_os_digitos_em_ordem_crescente():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_entrada_ja_ordenada_permanece_igual():
    assert sort_numbers('zero one two') == 'zero one two'


def test_r1_ordena_valores_repetidos():
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_r1_um_unico_numero_retorna_o_mesmo_numero():
    assert sort_numbers('seven') == 'seven'


def test_r1_menor_valor_zero_vai_para_o_inicio():
    assert sort_numbers('nine zero five') == 'zero five nine'


def test_r1_maior_valor_nine_vai_para_o_fim():
    assert sort_numbers('nine one eight') == 'one eight nine'


def test_r1_todos_os_valores_iguais_sao_mantidos():
    assert sort_numbers('four four four') == 'four four four'


def test_r1_saida_usa_somente_palavras_validas_da_entrada():
    entrada = 'eight three'
    resultado = sort_numbers(entrada)
    assert sorted(resultado.split()) == sorted(entrada.split())
