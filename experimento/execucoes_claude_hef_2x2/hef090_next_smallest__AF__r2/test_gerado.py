import pytest
from alvo import next_smallest


# R1 — Retorna o 2º menor elemento da lista; None se não existir.

def test_r1_exemplo_lista_crescente():
    # Exemplo da docstring: lista ordenada crescente
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    # Exemplo da docstring: lista desordenada
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_lista_vazia_retorna_none():
    # Exemplo da docstring: lista vazia não possui 2º menor elemento
    assert next_smallest([]) is None


def test_r1_elementos_iguais_retorna_none():
    # Exemplo da docstring: [1, 1] não possui 2º menor elemento distinto
    assert next_smallest([1, 1]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Valor-limite: um único elemento não possui 2º menor elemento
    assert next_smallest([7]) is None


def test_r1_dois_elementos_distintos_retorna_o_maior():
    # Valor-limite: com dois elementos distintos, o 2º menor é o maior
    assert next_smallest([10, 3]) == 10


def test_r1_todos_elementos_iguais_retorna_none():
    # Fronteira: todos iguais, não há 2º menor elemento
    assert next_smallest([4, 4, 4, 4]) is None


def test_r1_elementos_repetidos_do_menor_sao_ignorados():
    # Fronteira: o 2º menor deve ser um valor distinto do menor
    assert next_smallest([1, 1, 2, 3]) == 2


def test_r1_valores_negativos():
    # Entrada com inteiros negativos
    assert next_smallest([-5, -1, -3, 0]) == -3


def test_r1_lista_com_duplicatas_retorna_segundo_valor_distinto():
    # Fronteira: duplicatas no meio da lista
    assert next_smallest([3, 1, 1, 2, 2]) == 2
