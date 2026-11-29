import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que o limiar t.
# Retorna False caso contrário.

def test_r1_exemplo_docstring_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_um_valor_acima_retorna_false():
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # "Todos" os elementos de uma lista vazia estão abaixo do limiar (vacuamente verdadeiro).
    assert below_threshold([], 10) is True


def test_r1_valor_igual_ao_limiar_retorna_false():
    # Fronteira: "below" é estritamente menor, logo x == t não satisfaz a condição.
    assert below_threshold([5], 5) is False


def test_r1_valor_um_abaixo_do_limiar_retorna_true():
    # Fronteira: x == t - 1 está abaixo de t.
    assert below_threshold([4], 5) is True


def test_r1_valor_um_acima_do_limiar_retorna_false():
    # Fronteira: x == t + 1 não está abaixo de t.
    assert below_threshold([6], 5) is False


def test_r1_um_elemento_igual_ao_limiar_entre_outros_menores_retorna_false():
    # Basta um elemento que não seja menor que t para o resultado ser False.
    assert below_threshold([1, 5, 2], 5) is False


def test_r1_ultimo_elemento_acima_retorna_false():
    assert below_threshold([1, 2, 3, 100], 50) is False


def test_r1_primeiro_elemento_acima_retorna_false():
    assert below_threshold([100, 1, 2, 3], 50) is False


def test_r1_negativos_abaixo_do_limiar_retorna_true():
    assert below_threshold([-10, -5, -1], 0) is True


def test_r1_limiar_negativo_com_elemento_maior_retorna_false():
    assert below_threshold([-3, -1], -2) is False


def test_r1_limiar_zero_com_todos_positivos_retorna_false():
    assert below_threshold([1, 2, 3], 0) is False


def test_r1_lista_com_um_unico_elemento_abaixo_retorna_true():
    assert below_threshold([0], 1) is True
