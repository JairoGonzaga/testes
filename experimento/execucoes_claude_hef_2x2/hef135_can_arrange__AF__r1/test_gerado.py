import pytest
from alvo import can_arrange


# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; caso contrário, -1.

def test_r1_exemplo_docstring_retorna_indice_3():
    # Exemplo da docstring: 4 < 2? não; 3 < 4 sim, no índice 3.
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_inversao_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


def test_r1_array_vazio_retorna_menos_1():
    # Não existe elemento precedente, logo nenhum índice satisfaz a condição.
    assert can_arrange([]) == -1


def test_r1_um_elemento_retorna_menos_1():
    # Sem elemento imediatamente anterior, nenhum índice satisfaz a condição.
    assert can_arrange([7]) == -1


def test_r1_dois_elementos_em_ordem_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_dois_elementos_fora_de_ordem_retorna_indice_1():
    # arr[1] = 1 < arr[0] = 2, índice 1.
    assert can_arrange([2, 1]) == 1


def test_r1_inversao_no_inicio_retorna_indice_1():
    assert can_arrange([3, 1, 2, 4]) == 1


def test_r1_inversao_no_fim_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_multiplas_inversoes_retorna_o_maior_indice():
    # Inversões nos índices 1 (2<3? não) — verificar: 5>1 não; índices com
    # arr[i] < arr[i-1]: i=2 (3<5) e i=4 (2<4). Maior é 4.
    assert can_arrange([1, 5, 3, 6, 2]) == 4


def test_r1_todas_decrescentes_retorna_ultimo_indice():
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_r1_inversao_so_no_ultimo_par():
    assert can_arrange([1, 2, 3, 4, 3]) == 4


def test_r1_valores_negativos_com_inversao():
    # -1 < 0? não; -3 < -1 sim, índice 2.
    assert can_arrange([-5, -1, -3, 0]) == 2


def test_r1_valores_negativos_sem_inversao_retorna_menos_1():
    assert can_arrange([-3, -2, -1, 0]) == -1
