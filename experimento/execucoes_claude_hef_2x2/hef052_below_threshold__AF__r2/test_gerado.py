import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que o limite t.
# Retorna False se pelo menos um número não for menor que t.


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: todos os valores (1, 2, 4, 10) são < 100
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: o valor 20 não é < 5
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # Com lista vazia, "todos os números" são vacuamente menores que t
    assert below_threshold([], 10) is True


def test_r1_um_elemento_menor_que_t_retorna_true():
    assert below_threshold([3], 4) is True


def test_r1_um_elemento_igual_a_t_retorna_false():
    # Fronteira: valor igual ao limite não é "abaixo" do limite
    assert below_threshold([5], 5) is False


def test_r1_um_elemento_maior_que_t_retorna_false():
    assert below_threshold([6], 5) is False


def test_r1_elemento_igual_ao_limite_em_lista_com_outros_menores_retorna_false():
    # Fronteira dentro de uma lista com outros valores válidos
    assert below_threshold([1, 2, 5, 3], 5) is False


def test_r1_elemento_um_abaixo_do_limite_retorna_true():
    # Fronteira inferior: t - 1 ainda é menor que t
    assert below_threshold([4], 5) is True


def test_r1_todos_os_elementos_iguais_ao_limite_menos_um_retorna_true():
    assert below_threshold([4, 4, 4], 5) is True


def test_r1_numeros_negativos_menores_que_t_retornam_true():
    assert below_threshold([-10, -5, -1], 0) is True


def test_r1_numero_negativo_maior_ou_igual_a_t_retorna_false():
    assert below_threshold([-10, 0, -1], -1) is False


def test_r1_limite_negativo_com_todos_abaixo_retorna_true():
    assert below_threshold([-20, -15], -10) is True


def test_r1_limite_zero():
    assert below_threshold([-1, -2], 0) is True
    assert below_threshold([0], 0) is False
    assert below_threshold([1], 0) is False


def test_r1_valor_maximo_da_lista_define_resultado():
    # Basta um único elemento não-abaixo para retornar False
    assert below_threshold([1, 2, 3, 100, 4], 100) is False
    assert below_threshold([1, 2, 3, 99, 4], 100) is True
