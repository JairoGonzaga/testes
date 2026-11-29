import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que o limiar t.

def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: todos os elementos (1, 2, 4, 10) são menores que 100.
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: 20 não é menor que 5, portanto deve retornar False.
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_todos_menores_que_t_retorna_true():
    assert below_threshold([1, 2, 3], 10) is True


def test_r1_um_elemento_menor_que_t_retorna_true():
    assert below_threshold([5], 6) is True


def test_r1_um_elemento_maior_que_t_retorna_false():
    assert below_threshold([7], 6) is False


def test_r1_fronteira_elemento_igual_ao_limiar_retorna_false():
    # "Below" é estritamente menor: um elemento igual a t não está abaixo de t.
    assert below_threshold([5], 5) is False


def test_r1_fronteira_um_abaixo_do_limiar_retorna_true():
    assert below_threshold([4], 5) is True


def test_r1_fronteira_um_acima_do_limiar_retorna_false():
    assert below_threshold([6], 5) is False


def test_r1_um_elemento_igual_no_meio_da_lista_retorna_false():
    assert below_threshold([1, 5, 2], 5) is False


def test_r1_um_elemento_maior_no_fim_da_lista_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # "Todos os números" de uma lista vazia satisfazem a condição trivialmente.
    assert below_threshold([], 0) is True


def test_r1_numeros_negativos_abaixo_do_limiar_retorna_true():
    assert below_threshold([-10, -5, -1], 0) is True


def test_r1_numeros_negativos_acima_do_limiar_retorna_false():
    assert below_threshold([-10, -5, -1], -6) is False


def test_r1_limiar_negativo_com_elementos_positivos_retorna_false():
    assert below_threshold([1, 2, 3], -1) is False


def test_r1_limiar_zero_com_elementos_positivos_retorna_false():
    assert below_threshold([1], 0) is False


def test_r1_lista_com_duplicados_todos_abaixo_retorna_true():
    assert below_threshold([2, 2, 2], 3) is True


def test_r1_lista_com_duplicados_um_igual_ao_limiar_retorna_false():
    assert below_threshold([2, 3, 2], 3) is False
