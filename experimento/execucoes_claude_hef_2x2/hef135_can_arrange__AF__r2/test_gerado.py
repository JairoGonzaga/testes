import pytest
from alvo import can_arrange


# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; caso contrário -1.

def test_r1_exemplo_docstring_retorna_3():
    # Exemplo da docstring: 4 (índice 2) não é maior que 2... 3 (índice 3) é menor que 4.
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_quebra_retorna_menos_1():
    # Exemplo da docstring: array estritamente crescente não tem elemento quebrando a ordem.
    assert can_arrange([1, 2, 3]) == -1


def test_r1_retorna_maior_indice_quando_ha_varias_quebras():
    # Duas quebras: em índice 1 (2 < 5) e em índice 4 (1 < 6). Deve retornar o maior: 4.
    assert can_arrange([1, 5, 2, 4, 1, 6]) == 4


def test_r1_quebra_apenas_no_final_retorna_indice_final():
    # Única quebra no último elemento: índice 4 (2 < 3).
    assert can_arrange([1, 2, 3, 4, 2]) == 4


def test_r1_quebra_no_inicio_retorna_indice_1():
    # Primeiro elemento maior que o segundo: quebra no índice 1.
    assert can_arrange([5, 1, 2, 3]) == 1


# R1 — Valores-limite

def test_r1_lista_vazia_retorna_menos_1():
    # Sem elementos não há elemento precedente a comparar.
    assert can_arrange([]) == -1


def test_r1_lista_com_um_elemento_retorna_menos_1():
    # Um único elemento não tem elemento imediatamente anterior.
    assert can_arrange([7]) == -1


def test_r1_lista_com_dois_elementos_crescente_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_lista_com_dois_elementos_decrescente_retorna_1():
    # Quebra no índice 1 (1 < 2).
    assert can_arrange([2, 1]) == 1


def test_r1_valores_negativos_com_quebra():
    # -3 < -1 no índice 2 é quebra; -2 > -3 no índice 1 não é.
    assert can_arrange([-5, -1, -3, 0]) == 2


def test_r1_valores_negativos_sem_quebra_retorna_menos_1():
    assert can_arrange([-3, -2, -1, 0]) == -1


def test_r1_quebra_logo_apos_primeiro_par_retorna_indice_correto():
    # Quebra apenas no índice 1 (3 < 10), depois sempre crescente.
    assert can_arrange([1, 10, 3, 20, 30]) == 2
