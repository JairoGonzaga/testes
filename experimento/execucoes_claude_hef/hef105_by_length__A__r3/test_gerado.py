import pytest
from alvo import by_length


# R1 — Ordena os inteiros entre 1 e 9 (inclusive), inverte o resultado
# e substitui cada dígito pelo nome correspondente.

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_numeros_estranhos_sao_ignorados():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_apenas_numeros_fora_do_intervalo_retorna_lista_vazia():
    assert by_length([-1, 0, 10, 55]) == []


def test_r1_todos_os_digitos_de_um_a_nove_mapeados_corretamente():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


def test_r1_ordenacao_antes_da_inversao_com_entrada_desordenada():
    arr = [9, 3, 7, 1]
    # ordenado: [1, 3, 7, 9] -> invertido: [9, 7, 3, 1]
    assert by_length(arr) == ["Nine", "Seven", "Three", "One"]


def test_r1_elementos_repetidos_sao_preservados():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


# Valores-limite (fronteiras do intervalo 1..9)

def test_r1_limite_inferior_um_e_incluido():
    assert by_length([1]) == ["One"]


def test_r1_limite_superior_nove_e_incluido():
    assert by_length([9]) == ["Nine"]


def test_r1_zero_e_ignorado():
    assert by_length([0]) == []


def test_r1_dez_e_ignorado():
    assert by_length([10]) == []


def test_r1_menos_um_e_ignorado():
    assert by_length([-1]) == []


def test_r1_fronteiras_misturadas_com_valores_fora_do_intervalo():
    arr = [0, 1, 9, 10]
    # ordenado: [0, 1, 9, 10] (considerando só 1..9: [1, 9]) -> invertido: [9, 1]
    assert by_length(arr) == ["Nine", "One"]
