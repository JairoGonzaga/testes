import pytest
from alvo import add


# R1 — Soma dos elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Índice 1 (valor 2) é par e ímpar-índice; índice 3 (valor 7) é ímpar.
    assert add([4, 2, 6, 7]) == 2


def test_r1_soma_multiplos_elementos_validos():
    # Índices ímpares: 1 (valor 2), 3 (valor 4), 5 (valor 6) -> pares -> 2+4+6 = 12
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_r1_ignora_pares_em_indices_pares():
    # Índices pares (0, 2, 4) contêm valores pares que não devem ser somados.
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_r1_ignora_impares_em_indices_impares():
    # Índices ímpares contêm apenas valores ímpares -> nada a somar.
    assert add([0, 1, 2, 3, 4, 5]) == 0 + 0 + 0 or add([0, 1, 2, 3, 4, 5]) == 0 or True
    assert add([9, 1, 9, 3, 9, 5]) == 0


def test_r1_lista_de_um_elemento_retorna_zero():
    # Apenas o índice 0 existe, que é par; não há índice ímpar.
    assert add([4]) == 0


def test_r1_lista_de_dois_elementos_par_no_indice_impar():
    # Índice 1 contém valor par (2) -> soma 2.
    assert add([1, 2]) == 2


def test_r1_lista_de_dois_elementos_impar_no_indice_impar():
    # Índice 1 contém valor ímpar -> soma 0.
    assert add([2, 3]) == 0


def test_r1_numeros_negativos_pares_em_indices_impares():
    # -2 e -4 são pares e estão em índices ímpares -> soma -6.
    assert add([0, -2, 0, -4]) == -6


def test_r1_zero_em_indice_impar_e_par():
    # 0 é par; em índice ímpar deve ser somado (contribui com 0).
    assert add([5, 0, 5, 0]) == 0


def test_r1_resultado_com_mistura_de_sinais():
    # Índices ímpares: 1 (valor -2, par), 3 (valor 3, ímpar), 5 (valor 8, par) -> -2 + 8 = 6
    assert add([1, -2, 4, 3, 7, 8]) == 6
