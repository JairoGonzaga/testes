import pytest
from alvo import prod_signs


# R1 — Soma das magnitudes multiplicada pelo produto dos sinais (1, -1 ou 0)

def test_r1_exemplo_da_docstring_com_negativo():
    # [1, 2, 2, -4]: magnitudes somam 9; sinais: 1*1*1*-1 = -1 -> -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_da_docstring_com_zero():
    # Há um zero entre os elementos: produto dos sinais é 0 -> resultado 0
    assert prod_signs([0, 1]) == 0


def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_todos_positivos():
    # Produto dos sinais = 1; soma das magnitudes = 1 + 2 + 3 = 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_numero_par_de_negativos_mantem_sinal_positivo():
    # Dois negativos: produto dos sinais = 1; magnitudes 2 + 3 = 5
    assert prod_signs([-2, -3]) == 5


def test_r1_numero_impar_de_negativos_inverte_sinal():
    # Um negativo: produto dos sinais = -1; magnitudes 2 + 3 = 5
    assert prod_signs([-2, 3]) == -5


def test_r1_todos_negativos_quantidade_impar():
    # Três negativos: produto dos sinais = -1; magnitudes 1 + 2 + 3 = 6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_todos_negativos_quantidade_par():
    # Quatro negativos: produto dos sinais = 1; magnitudes 1+2+3+4 = 10
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_r1_unico_elemento_positivo():
    assert prod_signs([7]) == 7


def test_r1_unico_elemento_negativo():
    assert prod_signs([-7]) == -7


def test_r1_unico_elemento_zero():
    # Sinal 0 zera o produto dos sinais -> resultado 0
    assert prod_signs([0]) == 0


def test_r1_zero_anula_resultado_mesmo_com_negativos():
    # Mesmo com negativos, a presença de zero faz o produto dos sinais ser 0
    assert prod_signs([-5, 0, -3]) == 0


def test_r1_multiplos_zeros_resultam_em_zero():
    assert prod_signs([0, 0, 4, -2]) == 0


def test_r1_magnitudes_com_valores_grandes():
    # Produto dos sinais = 1; magnitudes 1000 + 2000 = 3000
    assert prod_signs([1000, -2000, 0 + 0 + 0 + 0] if False else [1000, 2000]) == 3000


def test_r1_negativo_grande_com_positivo():
    # Produto dos sinais = -1; magnitudes 1000 + 2000 = 3000
    assert prod_signs([-1000, 2000]) == -3000
