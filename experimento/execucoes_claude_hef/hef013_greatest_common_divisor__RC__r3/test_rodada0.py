"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual do código em produção. Se o comportamento mudar,
os testes devem falhar.
"""
import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_3_5():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_25_15():
    assert greatest_common_divisor(25, 15) == 5


# R1 — Caminho do laço `while b:`: b inicialmente zero (laço não executa)

def test_r1_b_zero_retorna_a():
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero():
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_zero_com_a_negativo():
    assert greatest_common_divisor(-12, 0) == -12


# R1 — a zero, b não zero (laço executa uma vez: a, b = b, 0 % b = b, 0)

def test_r1_a_zero_retorna_b():
    assert greatest_common_divisor(0, 9) == 9


def test_r1_a_zero_com_b_negativo():
    assert greatest_common_divisor(0, -9) == -9


# R1 — Laço com múltiplas iterações (algoritmo de Euclides)

def test_r1_euclides_multiplas_iteracoes():
    assert greatest_common_divisor(1071, 462) == 21


def test_r1_a_menor_que_b_primeira_troca():
    # Primeira iteração troca a e b pelo resto de 3 % 10 = 3
    assert greatest_common_divisor(3, 10) == 1


def test_r1_a_menor_que_b_com_divisor_comum():
    assert greatest_common_divisor(12, 18) == 6


def test_r1_a_maior_que_b_com_divisor_comum():
    assert greatest_common_divisor(18, 12) == 6


# R1 — Iguais

def test_r1_a_igual_b():
    assert greatest_common_divisor(10, 10) == 10


def test_r1_a_igual_b_um():
    assert greatest_common_divisor(1, 1) == 1


# R1 — Coprimos

def test_r1_coprimos_retorna_um():
    assert greatest_common_divisor(35, 64) == 1


def test_r1_um_com_qualquer_valor():
    assert greatest_common_divisor(1, 97) == 1
    assert greatest_common_divisor(97, 1) == 1


# R1 — Potências de dois e múltiplos

def test_r1_potencias_de_dois():
    assert greatest_common_divisor(1024, 256) == 256


def test_r1_multiplo_do_outro():
    assert greatest_common_divisor(100, 25) == 25
    assert greatest_common_divisor(25, 100) == 25


# R1 — Valores grandes

def test_r1_valores_grandes():
    assert greatest_common_divisor(10**18, 10**12) == 10**12


# R1 — Negativos (comportamento atual pelo operador % do Python)

def test_r1_a_negativo_b_positivo():
    assert greatest_common_divisor(-25, 15) == 5




def test_r1_ambos_negativos():
    # Resultado negativo: o código não normaliza o sinal
    assert greatest_common_divisor(-25, -15) == -5


def test_r1_negativo_com_coprimos():
    assert greatest_common_divisor(-3, 5) == 1


# R1 — Entradas de tipos inválidos: o código não valida tipos

def test_r1_float_inteiro_equivalente_retorna_float():
    # 4.0 e 6.0 passam pelo laço e o resultado é float
    resultado = greatest_common_divisor(4.0, 6.0)
    assert resultado == 2.0
    assert isinstance(resultado, float)


def test_r1_float_nao_inteiro_produz_resultado_fracionario():
    # Comportamento atual com floats não inteiros: sem validação
    assert greatest_common_divisor(5.5, 2) == 0.5


def test_r1_tipo_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 8)


def test_r1_divisao_por_zero_nao_ocorre_com_b_zero():
    # b == 0 encerra o laço antes do operador %, portanto não há ZeroDivisionError
    assert greatest_common_divisor(5, 0) == 5
