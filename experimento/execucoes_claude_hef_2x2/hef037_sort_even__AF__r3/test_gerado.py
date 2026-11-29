import pytest
from alvo import sort_even


# R1 — Valores nos índices pares são ordenados; índices ímpares permanecem iguais.

def test_r1_exemplo_docstring_lista_curta():
    # Exemplo da docstring: índices pares [1, 3] já estão ordenados.
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_lista_par():
    # Exemplo da docstring: índices pares [5, 3] -> [3, 5]; ímpares 6 e 4 mantidos.
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_ímpares_permanecem_inalterados():
    entrada = [9, 1, 7, 2, 5, 3]
    saida = sort_even(entrada)
    assert saida[1::2] == entrada[1::2]


def test_r1_pares_ordenados_em_lista_desordenada():
    # Índices pares: [8, 4, 6, 2] -> [2, 4, 6, 8]
    entrada = [8, 10, 4, 20, 6, 30, 2, 40]
    assert sort_even(entrada) == [2, 10, 4, 20, 6, 30, 8, 40]


def test_r1_mesmo_tamanho_da_entrada():
    entrada = [5, 6, 3, 4, 1]
    assert len(sort_even(entrada)) == len(entrada)


def test_r1_mesmos_elementos_que_a_entrada():
    entrada = [5, 6, 3, 4, 1]
    assert sorted(sort_even(entrada)) == sorted(entrada)


def test_r1_nao_altera_a_lista_original():
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    sort_even(entrada)
    assert entrada == copia


# R1 — Valores-limite (fronteiras).

def test_r1_lista_vazia():
    assert sort_even([]) == []


def test_r1_um_elemento():
    assert sort_even([42]) == [42]


def test_r1_dois_elementos_nao_ordenados_nos_pares():
    # Só há um índice par (0); nada a reordenar nele, ímpar intacto.
    assert sort_even([7, 3]) == [7, 3]


def test_r1_elementos_iguais():
    assert sort_even([2, 2, 2, 2]) == [2, 2, 2, 2]


def test_r1_numeros_negativos():
    # Índices pares: [-1, -5, 0] -> [-5, -1, 0]; ímpares -2, 4 mantidos? (índices 1 e 3)
    entrada = [-1, -2, -5, 4, 0]
    assert sort_even(entrada) == [-5, -2, -1, 4, 0]


def test_r1_lista_ja_ordenada_nos_pares():
    entrada = [1, 9, 2, 8, 3, 7]
    assert sort_even(entrada) == [1, 9, 2, 8, 3, 7]


def test_r1_lista_inteiramente_invertida_nos_pares():
    entrada = [5, 0, 4, 0, 3, 0, 2, 0, 1]
    assert sort_even(entrada) == [1, 0, 2, 0, 3, 0, 4, 0, 5]
