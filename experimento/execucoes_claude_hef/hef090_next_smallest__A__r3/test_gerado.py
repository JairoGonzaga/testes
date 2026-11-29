import pytest

from alvo import next_smallest


# R1 — Retorna o 2º menor elemento da lista; retorna None se não existir.

def test_r1_exemplo_lista_crescente():
    # Exemplo da docstring: [1, 2, 3, 4, 5] -> 2
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    # Exemplo da docstring: [5, 1, 4, 3, 2] -> 2
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_lista_vazia_retorna_none():
    # Exemplo da docstring: [] -> None
    assert next_smallest([]) is None


def test_r1_elementos_iguais_retorna_none():
    # Exemplo da docstring: [1, 1] -> None (não existe 2º menor elemento distinto)
    assert next_smallest([1, 1]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Fronteira: lista com apenas um elemento não possui 2º menor elemento
    assert next_smallest([7]) is None


def test_r1_dois_elementos_distintos_retorna_o_maior():
    # Fronteira: com dois elementos distintos, o 2º menor é o maior dos dois
    assert next_smallest([3, 8]) == 8


def test_r1_dois_elementos_distintos_ordem_invertida():
    # Fronteira: independe da ordem de entrada
    assert next_smallest([8, 3]) == 8


def test_r1_valores_negativos():
    # Entradas inteiras negativas são válidas
    assert next_smallest([-5, -1, -3, -2]) == -3


def test_r1_misto_negativos_e_positivos():
    assert next_smallest([10, -4, 0, 2]) == 0


def test_r1_duplicatas_do_menor_nao_contam_como_segundo():
    # [1, 1, 2] -> o 2º menor distinto é 2
    assert next_smallest([1, 1, 2]) == 2


def test_r1_todos_iguais_com_mais_elementos_retorna_none():
    assert next_smallest([4, 4, 4, 4]) is None


def test_r1_elementos_repetidos_do_segundo_menor():
    # [2, 2, 2, 5, 9] -> o 2º menor distinto é 5
    assert next_smallest([2, 2, 2, 5, 9]) == 5


def test_r1_maior_valor_inteiro_grande():
    assert next_smallest([10**12, 10**15, 10**9]) == 10**12
