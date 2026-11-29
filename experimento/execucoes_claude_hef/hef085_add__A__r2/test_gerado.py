import pytest
from alvo import add


# R1 — Soma dos elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Índice 1 (valor 2, par) é ímpar-índice -> soma 2. Índice 3 (valor 7) é ímpar -> ignorado.
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_retorna_zero():
    # Único elemento está no índice 0 (par), logo não é considerado.
    assert add([2]) == 0


def test_r1_lista_com_um_elemento_impar_retorna_zero():
    assert add([3]) == 0


def test_r1_apenas_indices_pares_nao_contribuem():
    # Índices 0 e 2 são pares; valores pares nessas posições são ignorados.
    assert add([2, 1, 4]) == 0


def test_r1_elementos_pares_em_indices_impares_sao_somados():
    # Índices ímpares: 1 (valor 2) e 3 (valor 4) -> 2 + 4 = 6.
    assert add([1, 2, 3, 4, 5]) == 6


def test_r1_elementos_impares_em_indices_impares_sao_ignorados():
    # Índices ímpares contêm apenas valores ímpares -> soma 0.
    assert add([2, 3, 4, 5]) == 0


def test_r1_mistura_de_pares_e_impares_em_indices_impares():
    # Índice 1 = 4 (par, soma), índice 3 = 5 (ímpar, ignora), índice 5 = 8 (par, soma).
    assert add([0, 4, 1, 5, 2, 8]) == 12


def test_r1_valores_negativos_pares_em_indices_impares():
    # -2 e -4 são pares; índices 1 e 3 são ímpares -> -6.
    assert add([1, -2, 3, -4]) == -6


def test_r1_zero_em_indice_impar_contribui_com_zero():
    # 0 é par, mas soma 0 não altera o resultado.
    assert add([5, 0, 7, 8]) == 8


def test_r1_lista_com_muitos_elementos():
    lst = list(range(10))  # [0..9]
    # Índices ímpares: 1,3,5,7,9 -> valores 1,3,5,7,9; pares entre eles: nenhum.
    assert add(lst) == 0
    lst2 = [x * 2 for x in range(10)]  # [0,2,4,...,18]
    # Índices ímpares: 1,3,5,7,9 -> valores 2,6,10,14,18 (todos pares) -> soma 50.
    assert add(lst2) == 50
