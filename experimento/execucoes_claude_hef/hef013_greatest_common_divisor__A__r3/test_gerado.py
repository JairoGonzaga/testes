import pytest

from alvo import greatest_common_divisor


# R1 — Retorna o máximo divisor comum (MDC) de dois inteiros a e b.
# Exemplos da docstring: (3, 5) -> 1 ; (25, 15) -> 5


def test_r1_exemplo_primos_entre_si_retorna_1():
    # Exemplo da docstring: 3 e 5 são primos entre si
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_mdc_25_15_retorna_5():
    # Exemplo da docstring
    assert greatest_common_divisor(25, 15) == 5


def test_r1_mdc_de_numeros_iguais_e_o_proprio_numero():
    assert greatest_common_divisor(12, 12) == 12


def test_r1_mdc_quando_um_divide_o_outro():
    # 4 divide 20, logo o MDC é 4
    assert greatest_common_divisor(4, 20) == 4
    assert greatest_common_divisor(20, 4) == 4


def test_r1_mdc_e_comutativo():
    assert greatest_common_divisor(18, 48) == greatest_common_divisor(48, 18)


def test_r1_mdc_com_um_dos_valores_igual_a_1():
    # 1 é divisor de qualquer inteiro, logo o MDC é 1
    assert greatest_common_divisor(1, 97) == 1
    assert greatest_common_divisor(97, 1) == 1


def test_r1_mdc_com_zero_retorna_o_outro_valor():
    # Valor-limite: MDC(a, 0) = |a|, pois todo inteiro divide 0
    assert greatest_common_divisor(0, 7) == 7
    assert greatest_common_divisor(7, 0) == 7


def test_r1_resultado_divide_ambos_os_argumentos():
    a, b = 462, 1071
    resultado = greatest_common_divisor(a, b)
    assert a % resultado == 0
    assert b % resultado == 0


def test_r1_mdc_de_numeros_grandes():
    # 2**40 e 2**20 * 3 têm MDC 2**20
    assert greatest_common_divisor(2**40, 2**20 * 3) == 2**20
