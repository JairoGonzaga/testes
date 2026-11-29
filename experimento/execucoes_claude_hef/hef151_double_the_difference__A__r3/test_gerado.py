import pytest
from alvo import double_the_difference


# R1 — Soma dos quadrados dos números ímpares, ignorando negativos e não inteiros.
# Exemplos da docstring.

def test_r1_exemplo_misto_com_pares_e_zero():
    # double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_apenas_negativos_e_pares_retorna_zero():
    # double_the_difference([-1, -2, 0]) == 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_ignora_negativo_impar_e_soma_positivo_impar():
    # double_the_difference([9, -2]) == 81
    assert double_the_difference([9, -2]) == 81


def test_r1_apenas_zero_retorna_zero():
    # double_the_difference([0]) == 0
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    # If the input list is empty, return 0.
    assert double_the_difference([]) == 0


# R1 — Valores-limite e casos de fronteira derivados da regra.

def test_r1_unico_impar_positivo_retorna_seu_quadrado():
    assert double_the_difference([1]) == 1


def test_r1_unico_impar_negativo_retorna_zero():
    # Negativos são ignorados.
    assert double_the_difference([-1]) == 0


def test_r1_par_positivo_nao_contribui():
    assert double_the_difference([2]) == 0


def test_r1_todos_impares_positivos_somam_quadrados():
    # 1^2 + 3^2 + 5^2 = 1 + 9 + 25 = 35
    assert double_the_difference([1, 3, 5]) == 35


def test_r1_impares_repetidos_contam_cada_ocorrencia():
    # 3^2 + 3^2 = 18
    assert double_the_difference([3, 3]) == 18


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([3, 1, 2]) == double_the_difference([1, 2, 3]) == 10


# R1 — Entradas não inteiras devem ser ignoradas.

def test_r1_ignora_float_mesmo_que_pareca_impar():
    # 3.0 não é inteiro; deve ser ignorado.
    assert double_the_difference([3.0]) == 0


def test_r1_ignora_float_nao_inteiro():
    assert double_the_difference([1.5, 2.5]) == 0


def test_r1_ignora_string_na_lista():
    assert double_the_difference(["3"]) == 0


def test_r1_mistura_validos_e_nao_inteiros_soma_apenas_validos():
    # Apenas 3 (ímpar inteiro positivo) conta: 9. Os demais são ignorados.
    assert double_the_difference([3, 2.5, "7", -5, 4]) == 9
