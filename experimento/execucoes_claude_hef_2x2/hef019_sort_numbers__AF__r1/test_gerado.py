import pytest

from alvo import sort_numbers


# R1 — Entrada é uma string delimitada por espaços com numerais de 'zero' a 'nine';
#      a saída é a mesma string com os números ordenados do menor para o maior.


def test_r1_exemplo_da_docstring():
    # R1: exemplo documentado na especificação
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_de_zero_a_nine():
    # R1: todos os numerais válidos, em ordem embaralhada
    entrada = 'nine eight seven six five four three two one zero'
    esperado = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == esperado


def test_r1_ja_ordenado_permanece_igual():
    # R1: entrada já ordenada deve ser devolvida sem alterações
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_r1_palavras_repetidas_sao_mantidas():
    # R1: repetições fazem parte da entrada e devem aparecer na saída
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_r1_menor_e_maior_valor_nas_fronteiras():
    # R1: valores-limite 'zero' (menor) e 'nine' (maior)
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_entrada_com_unico_numeral():
    # R1: fronteira de tamanho mínimo com um único elemento
    assert sort_numbers('five') == 'five'


def test_r1_entrada_vazia():
    # R1: string vazia não contém numerais; a saída deve ser vazia
    assert sort_numbers('') == ''
