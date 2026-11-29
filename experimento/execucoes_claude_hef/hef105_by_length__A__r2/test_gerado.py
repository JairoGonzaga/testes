import pytest
from alvo import by_length


# R1 — Ordenar apenas inteiros entre 1 e 9 (inclusive), inverter, e mapear para nomes.

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_numeros_estranhos_sao_ignorados():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_todos_os_digitos_de_um_a_nove_mapeiam_corretamente():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five",
        "Four", "Three", "Two", "One",
    ]


def test_r1_ordena_antes_de_inverter():
    # Entrada desordenada: deve ser ordenada (crescente) e depois invertida (decrescente).
    arr = [3, 1, 2]
    assert by_length(arr) == ["Three", "Two", "One"]


def test_r1_valores_repetidos_sao_mantidos():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


def test_r1_apenas_numeros_estranhos_retorna_lista_vazia():
    arr = [0, 10, -5, 100]
    assert by_length(arr) == []


# Valores-limite da faixa 1..9 (R1)

def test_r1_limite_inferior_um_e_incluido():
    assert by_length([1]) == ["One"]


def test_r1_limite_superior_nove_e_incluido():
    assert by_length([9]) == ["Nine"]


def test_r1_zero_e_ignorado_fronteira_inferior_exterior():
    assert by_length([0]) == []


def test_r1_dez_e_ignorado_fronteira_superior_exterior():
    assert by_length([10]) == []


def test_r1_menos_um_e_ignorado():
    assert by_length([-1]) == []


def test_r1_fronteiras_misturadas_com_valores_validos():
    arr = [0, 1, 9, 10]
    assert by_length(arr) == ["Nine", "One"]
