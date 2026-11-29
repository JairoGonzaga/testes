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
    # Exemplo da docstring: [1, 1] -> None
    # Não há um 2º menor elemento distinto do menor.
    assert next_smallest([1, 1]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Fronteira: apenas um elemento não possui 2º menor.
    assert next_smallest([7]) is None


def test_r1_dois_elementos_distintos_retorna_o_maior():
    # Fronteira: com dois elementos distintos, o 2º menor é o maior deles.
    assert next_smallest([3, 8]) == 8
    assert next_smallest([8, 3]) == 8


def test_r1_elementos_repetidos_do_menor_sao_ignorados():
    # O 2º menor é o 2º menor valor distinto, não a 2ª ocorrência do menor.
    assert next_smallest([1, 1, 2]) == 2
    assert next_smallest([2, 1, 1, 1]) == 2


def test_r1_menor_repetido_seguido_de_valor_distinto_maior():
    # Há um único menor repetido; o 2º menor distinto deve ser retornado.
    assert next_smallest([4, 4, 4, 9, 9]) == 9


def test_r1_inteiros_negativos():
    # A regra vale para inteiros em geral, inclusive negativos.
    assert next_smallest([-5, -1, -3]) == -3


def test_r1_inteiros_negativos_e_positivos():
    assert next_smallest([10, -2, 0, -7]) == -2


def test_r1_menor_valor_no_fim_da_lista():
    assert next_smallest([9, 8, 7, 6, 1, 0]) == 1


def test_r1_lista_ja_ordenada_decrescente():
    assert next_smallest([5, 4, 3, 2, 1]) == 2
