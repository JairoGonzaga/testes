import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 — Retorna None para lista vazia
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_lista_vazia_nao_retorna_zero():
    # Garante que None é distinto de 0 (falsy, mas não None)
    assert prod_signs([]) is not 0
    assert prod_signs([]) != 0


# ---------------------------------------------------------------------------
# R1 — Caminho "if not arr" com entrada não vazia (lado oposto da condição)
# ---------------------------------------------------------------------------

def test_r1_lista_nao_vazia_nao_retorna_none():
    assert prod_signs([1]) is not None


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_2():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_3():
    assert prod_signs([]) is None


# ---------------------------------------------------------------------------
# R1 — Ramo "0 in arr" (verdadeiro): produto zero, soma das magnitudes
# ---------------------------------------------------------------------------

def test_r1_zero_no_inicio_zera_sinal():
    assert prod_signs([0, 5, 3]) == 0


def test_r1_zero_no_meio_zera_sinal():
    assert prod_signs([2, 0, -3]) == 0


def test_r1_zero_no_fim_zera_sinal():
    assert prod_signs([-2, -3, 0]) == 0


def test_r1_apenas_zero_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_multiplos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_zero_com_negativos_retorna_zero():
    assert prod_signs([0, -1, -2, -3]) == 0


# ---------------------------------------------------------------------------
# R1 — Ramo "0 in arr" (falso): sinal via paridade de negativos
# ---------------------------------------------------------------------------

def test_r1_sem_zero_sem_negativos_sinal_positivo():
    # (-1)**0 = 1 -> soma das magnitudes
    assert prod_signs([1, 2, 3]) == 6


def test_r1_sem_zero_um_negativo_sinal_negativo():
    # (-1)**1 = -1
    assert prod_signs([1, -2, 3]) == -6


def test_r1_sem_zero_dois_negativos_sinal_positivo():
    # (-1)**2 = 1
    assert prod_signs([-1, -2, 3]) == 6


def test_r1_sem_zero_tres_negativos_sinal_negativo():
    # (-1)**3 = -1
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_sem_zero_quatro_negativos_sinal_positivo():
    # (-1)**4 = 1
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_r1_negativo_unico_inverte_soma():
    assert prod_signs([-5]) == -5


def test_r1_positivo_unico():
    assert prod_signs([5]) == 5


def test_r1_negativo_unico_grande():
    assert prod_signs([-100]) == -100


# ---------------------------------------------------------------------------
# R1 — Valores-limite do filtro "x < 0": zero não conta como negativo
# (zero já é tratado antes, mas valida a fronteira 0 vs -1 vs 1)
# ---------------------------------------------------------------------------

def test_r1_limite_menos_um_conta_como_negativo():
    assert prod_signs([-1]) == -1


def test_r1_limite_um_nao_conta_como_negativo():
    assert prod_signs([1]) == 1


def test_r1_limite_entre_negativo_e_zero():
    # -1 é negativo; combinado com 0 o resultado é 0
    assert prod_signs([-1, 0]) == 0


# ---------------------------------------------------------------------------
# R1 — abs(): magnitudes de números de diferentes ordens
# ---------------------------------------------------------------------------

def test_r1_magnitude_com_valores_grandes():
    assert prod_signs([1000, -2000]) == -3000


def test_r1_magnitude_soma_com_sinal_negativo_global():
    assert prod_signs([10, 20, -30]) == -60


# ---------------------------------------------------------------------------
# R1 — Entradas mistas e combinações
# ---------------------------------------------------------------------------

def test_r1_mistura_positivos_negativos_paridade_par():
    assert prod_signs([3, -1, 4, -1, 5]) == 14


def test_r1_mistura_positivos_negativos_paridade_impar():
    assert prod_signs([3, -1, 4, 1, 5]) == -14


def test_r1_lista_com_um_elemento_zero():
    assert prod_signs([0]) == 0


def test_r1_lista_longa_sem_zero_paridade_impar():
    arr = [1, 2, 3, 4, 5, -6]
    assert prod_signs(arr) == -21


def test_r1_lista_longa_sem_zero_paridade_par():
    arr = [1, 2, 3, 4, 5, -6, -7]
    assert prod_signs(arr) == 28
