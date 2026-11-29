import pytest
from alvo import by_length


# R1 — Ordena os inteiros entre 1 e 9 (inclusive), inverte o resultado e
# substitui cada dígito pelo nome correspondente. Valores fora de 1..9 são ignorados.

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_array_vazio_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_numeros_estranhos_sao_ignorados():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_todos_os_digitos_de_um_a_nove():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


def test_r1_ordem_invertida_de_entrada_ordenada_crescente():
    arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One"
    ]


def test_r1_repeticoes_sao_mantidas():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


def test_r1_fronteira_inferior_um_incluido():
    assert by_length([1]) == ["One"]


def test_r1_fronteira_superior_nove_incluido():
    assert by_length([9]) == ["Nine"]


def test_r1_fronteira_zero_ignorado():
    assert by_length([0]) == []


def test_r1_fronteira_dez_ignorado():
    assert by_length([10]) == []


def test_r1_negativos_ignorados_mesmo_com_modulo_valido():
    assert by_length([-1, -9]) == []


def test_r1_somente_valores_fora_do_intervalo_retorna_vazio():
    assert by_length([0, 10, -5, 100]) == []


def test_r1_mistura_validos_e_invalidos_mantem_apenas_validos():
    arr = [3, 0, 7, 10, -2, 1]
    # Válidos: 3, 7, 1 -> ordenados [1, 3, 7] -> invertidos [7, 3, 1]
    assert by_length(arr) == ["Seven", "Three", "One"]


def test_r1_nome_do_digito_é_substituido_corretamente_por_valor():
    # Cada dígito 1..9 deve mapear exatamente para seu nome em inglês
    mapa = {
        1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five",
        6: "Six", 7: "Seven", 8: "Eight", 9: "Nine",
    }
    for digito, nome in mapa.items():
        assert by_length([digito]) == [nome]
