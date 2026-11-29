"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere esses resultados deve fazer os testes falharem.
"""
import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_3_5():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_25_15():
    assert greatest_common_divisor(25, 15) == 5


# R1 — Caminho do laço: b == 0 não entra no laço e retorna a


def test_r1_b_zero_retorna_a():
    # while b: é falso logo na primeira checagem
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero():
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_zero_com_a_negativo():
    assert greatest_common_divisor(-12, 0) == -12


# R1 — a == 0 com b != 0: primeira iteração gera (b, 0 % b) = (b, 0) e retorna b


def test_r1_a_zero_retorna_b():
    assert greatest_common_divisor(0, 9) == 9


def test_r1_a_zero_b_negativo():
    assert greatest_common_divisor(0, -9) == -9


# R1 — Laço com uma iteração (a % b == 0 logo de início)


def test_r1_um_divide_o_outro_a_maior():
    assert greatest_common_divisor(12, 4) == 4


def test_r1_um_divide_o_outro_b_maior():
    assert greatest_common_divisor(4, 12) == 4


def test_r1_iguais():
    assert greatest_common_divisor(10, 10) == 10


def test_r1_iguais_um():
    assert greatest_common_divisor(1, 1) == 1


# R1 — Laço com múltiplas iterações (algoritmo de Euclides)


def test_r1_euclides_multiplas_iteracoes():
    assert greatest_common_divisor(1071, 462) == 21


def test_r1_coprimos_grandes():
    assert greatest_common_divisor(97, 89) == 1


def test_r1_potencias_de_dois():
    assert greatest_common_divisor(1024, 256) == 256


def test_r1_fibonacci_consecutivos():
    # Fibonacci consecutivos são coprimos; exige várias iterações
    assert greatest_common_divisor(832040, 514229) == 1


# R1 — Valores-limite: a menor que b e b menor que a


def test_r1_a_menor_que_b():
    assert greatest_common_divisor(15, 25) == 5


def test_r1_a_maior_que_b():
    assert greatest_common_divisor(25, 15) == 5


def test_r1_a_e_b_com_fator_comum_maior():
    assert greatest_common_divisor(48, 180) == 12


# R1 — Valores-limite com 1 (elemento neutro do MDC)


def test_r1_um_com_outro_numero():
    assert greatest_common_divisor(1, 999) == 1


def test_r1_numero_com_um_invertido():
    assert greatest_common_divisor(999, 1) == 1


# R1 — Entradas negativas (o código não as trata especialmente; fixa o resultado atual
# do operador % do Python, que usa o sinal do divisor)


def test_r1_a_negativo_b_positivo():
    assert greatest_common_divisor(-25, 15) == 5


def test_r1_a_positivo_b_negativo():
    assert greatest_common_divisor(25, -15) == -5


def test_r1_ambos_negativos():
    assert greatest_common_divisor(-25, -15) == -5


def test_r1_negativo_com_zero_em_b_retorna_negativo():
    assert greatest_common_divisor(-7, 0) == -7


# R1 — Grandes inteiros (Python não tem overflow)


def test_r1_inteiros_muito_grandes():
    a = 2**100
    b = 2**60
    assert greatest_common_divisor(a, b) == 2**60


def test_r1_inteiros_grandes_coprimos():
    a = 2**61 - 1  # primo de Mersenne
    b = 2**31 - 1  # primo de Mersenne
    assert greatest_common_divisor(a, b) == 1


# R1 — Tipo de retorno


def test_r1_retorna_int():
    resultado = greatest_common_divisor(18, 12)
    assert isinstance(resultado, int)
    assert resultado == 6


# R1 — Entradas não inteiras: o código não valida tipos. Estes testes fixam o
# comportamento atual para o caso em que o operador % funciona com float.


def test_r1_float_inteiro_equivalente():
    # 12.0 % 8.0 funciona e o laço termina com resultado float
    assert greatest_common_divisor(12.0, 8.0) == 4.0


def test_r1_float_nao_inteiro_fixa_resultado_atual():
    # O laço termina com resultado float; fixa o valor atual
    assert greatest_common_divisor(7.5, 2.5) == 2.5


# R1 — Entradas inválidas que o código não trata: fixa a exceção atual


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)


def test_r1_divisao_por_zero_nao_ocorre_com_b_zero():
    # b == 0 nunca chega ao operador %, então não há ZeroDivisionError
    assert greatest_common_divisor(5, 0) == 5
