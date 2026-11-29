import pytest
from alvo import sort_even


# R1 — Valores nos índices pares são ordenados entre si; índices ímpares permanecem idênticos.

def test_r1_exemplo_da_docstring_lista_curta():
    # Exemplo 1 da docstring: índices pares (0, 2) = [1, 3] já estão ordenados
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_da_docstring_lista_par():
    # Exemplo 2 da docstring: índices pares (0, 2) = [5, 3] -> [3, 5]; ímpares (1, 3) = [6, 4] preservados
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_indices_impares_permanecem_identicos():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2]
    resultado = sort_even(entrada)
    assert [resultado[i] for i in range(1, len(entrada), 2)] == [entrada[i] for i in range(1, len(entrada), 2)]


def test_r1_indices_pares_ficam_ordenados():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2]
    resultado = sort_even(entrada)
    pares = [resultado[i] for i in range(0, len(entrada), 2)]
    assert pares == sorted(pares)


def test_r1_indices_pares_contem_os_mesmos_valores_originais():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2]
    resultado = sort_even(entrada)
    pares_originais = sorted(entrada[i] for i in range(0, len(entrada), 2))
    pares_resultado = sorted(resultado[i] for i in range(0, len(resultado), 2))
    assert pares_resultado == pares_originais


def test_r1_resultado_tem_mesmo_tamanho_da_entrada():
    entrada = [5, 6, 3, 4, 1]
    assert len(sort_even(entrada)) == len(entrada)


def test_r1_nao_modifica_lista_original_e_retorna_lista():
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    resultado = sort_even(entrada)
    assert isinstance(resultado, list)
    assert entrada == copia


# Valores-limite (fronteiras) derivados de R1

def test_r1_lista_vazia():
    assert sort_even([]) == []


def test_r1_um_elemento():
    assert sort_even([42]) == [42]


def test_r1_dois_elementos_pares_fora_de_ordem_ignora_ordenacao_do_ultimo_indice_impar():
    # Apenas o índice 0 é par: nada a reordenar, o ímpar (índice 1) permanece igual
    assert sort_even([7, 3]) == [7, 3]


def test_r1_valores_repetidos_nos_indices_pares():
    assert sort_even([4, 1, 4, 2, 1, 3]) == [1, 1, 4, 2, 4, 3]


def test_r1_todos_iguais():
    assert sort_even([2, 2, 2, 2]) == [2, 2, 2, 2]


def test_r1_lista_ja_ordenada_nao_muda():
    entrada = [1, 2, 3, 4, 5, 6]
    assert sort_even(entrada) == entrada


def test_r1_valores_negativos_e_zero():
    assert sort_even([0, -1, -5, 3, -2]) == [-5, -1, -2, 3, 0]
