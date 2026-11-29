import pytest
from alvo import prod_signs


# R1 — Soma dos módulos multiplicada pelo produto dos sinais (1, -1 ou 0)

def test_r1_exemplo_docstring_sinais_mistos():
    # Módulos: 1+2+2+4 = 9; sinais: 1*1*1*-1 = -1 -> -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_com_zero():
    # Um zero torna o produto dos sinais igual a 0 -> resultado 0
    assert prod_signs([0, 1]) == 0


def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_todos_positivos():
    # Módulos: 1+2+3 = 6; sinais: 1 -> 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_quantidade_par_de_negativos_resulta_positivo():
    # Módulos: 1+2 = 3; sinais: (-1)*(-1) = 1 -> 3
    assert prod_signs([-1, -2]) == 3


def test_r1_quantidade_impar_de_negativos_resulta_negativo():
    # Módulos: 1+2+3 = 6; sinais: (-1)*(-1)*(-1) = -1 -> -6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_elemento_unico_positivo():
    assert prod_signs([5]) == 5


def test_r1_elemento_unico_negativo():
    assert prod_signs([-5]) == -5


def test_r1_elemento_unico_zero():
    # Módulo 0, sinal 0 -> 0
    assert prod_signs([0]) == 0


def test_r1_zero_no_meio_anula_resultado():
    assert prod_signs([3, 0, -4]) == 0


def test_r1_varios_zeros_resultam_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_negativos_e_zero_resultam_zero():
    assert prod_signs([-1, 0, -2]) == 0


def test_r1_resultado_independe_da_ordem():
    # Mesmos elementos em ordem diferente: mesmo resultado
    assert prod_signs([-4, 2, 1, 2]) == prod_signs([1, 2, 2, -4]) == -9


def test_r1_lista_com_apenas_negativos_quantidade_par():
    # Módulos: 4+4 = 8; sinais: (-1)^2 = 1 -> 8
    assert prod_signs([-4, -4]) == 8


def test_r1_valores_grandes_mantem_precisao():
    # Módulos: 1000000+2000000 = 3000000; sinais: -1 -> -3000000
    assert prod_signs([1000000, -2000000]) == -3000000
