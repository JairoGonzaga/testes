import pytest
from alvo import add


# R1 — Soma dos elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Índice 1 (valor 2) é par e está em índice ímpar; índice 3 (valor 7) é ímpar.
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_nao_soma_nada():
    # Único elemento está no índice 0 (par), logo nada é somado.
    assert add([4]) == 0


def test_r1_lista_com_dois_elementos_soma_o_segundo_se_par():
    assert add([1, 2]) == 2


def test_r1_lista_com_dois_elementos_segundo_impar_retorna_zero():
    assert add([2, 1]) == 0


def test_r1_ignora_pares_em_indices_pares():
    # Pares nos índices 0 e 2 não devem ser somados.
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_soma_todos_pares_em_indices_impares():
    # Índices ímpares: 1, 3, 5 com valores 2, 4, 6 (todos pares).
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_r1_ignora_impares_em_indices_impares():
    # Índices ímpares contêm valores ímpares: nada deve ser somado.
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_r1_mistura_de_pares_e_impares_em_indices_impares():
    # Índice 1: 4 (par, soma), índice 3: 5 (ímpar, ignora), índice 5: 8 (par, soma).
    assert add([0, 4, 1, 5, 2, 8]) == 12


def test_r1_valores_negativos_pares_em_indices_impares():
    # -2 e -4 são pares; índices 1 e 3.
    assert add([7, -2, 9, -4]) == -6


def test_r1_zero_em_indice_impar_e_par_somado():
    # 0 é par; índice 1 é ímpar, então soma 0.
    assert add([5, 0]) == 0


def test_r1_lista_com_elementos_repetidos():
    # Índices ímpares: 2, 2, 2 (pares, somados).
    assert add([1, 2, 1, 2, 1, 2]) == 6
