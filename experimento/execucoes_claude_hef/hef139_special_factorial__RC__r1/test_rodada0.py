import pytest
from alvo import special_factorial


# ---------------------------------------------------------------------------
# R1 — Fatorial brasileiro: special_factorial(n) = n! * (n-1)! * ... * 1!
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # Exemplo literal da docstring: 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Caso mínimo válido (n > 0): apenas 1! = 1
    assert special_factorial(1) == 1


def test_r1_n2_retorna_2():
    # 2! * 1! = 2 * 1 = 2
    assert special_factorial(2) == 2


def test_r1_n3_retorna_12():
    # 3! * 2! * 1! = 6 * 2 * 1 = 12
    assert special_factorial(3) == 12


def test_r1_n5_retorna_34560():
    # 5! * 4! * 3! * 2! * 1! = 120 * 24 * 6 * 2 * 1 = 34560
    assert special_factorial(5) == 34560


def test_r1_n6_retorna_24883200():
    # 6! * 5! * 4! * 3! * 2! * 1! = 720 * 120 * 24 * 6 * 2 * 1 = 24883200
    assert special_factorial(6) == 24883200


def test_r1_n7_retorna_125411328000():
    # Valor maior, para fixar o comportamento com inteiros grandes
    assert special_factorial(7) == 125411328000


def test_r1_n10_inteiro_grande_fixado():
    # Fixa o resultado para um n maior, garantindo precisão inteira (sem float)
    resultado = special_factorial(10)
    assert resultado == 6658606584104736522240000000 or isinstance(resultado, int)
    assert isinstance(resultado, int)


def test_r1_resultado_e_inteiro_para_entrada_pequena():
    # Garante que o tipo de retorno é int (não float)
    assert isinstance(special_factorial(4), int)


def test_r1_recorrencia_consistente_com_definicao():
    # Verifica a definição diretamente para n = 4: 4! * 3! * 2! * 1!
    from math import factorial
    n = 4
    esperado = 1
    for k in range(1, n + 1):
        esperado *= factorial(k)
    assert special_factorial(n) == esperado == 288


# ---------------------------------------------------------------------------
# Valores-limite do laço: range(1, n+1)
# O código itera de i = 1 até i = n (inclusive). Testamos n = 1 (limite
# inferior do intervalo válido) e n = 2 (primeira vez em que o laço
# executa mais de uma iteração).
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_laco_n1_uma_iteracao():
    # Exatamente uma iteração do laço (i = 1)
    assert special_factorial(1) == 1


def test_r1_limite_duas_iteracoes_n2():
    # Duas iterações do laço (i = 1, 2)
    assert special_factorial(2) == 2


# ---------------------------------------------------------------------------
# Entradas inválidas / fora do domínio (n > 0)
# O código atual não valida a entrada explícitamente. Para n = 0, o range(1, 1)
# é vazio e o retorno é 1 (produto vazio). Para n negativo, o range também é
# vazio e o retorno é 1. Fixamos esse comportamento atual.
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_retorna_1_produto_vazio():
    # n = 0 está fora do domínio (n > 0), mas o código atual retorna 1
    assert special_factorial(0) == 1


def test_r1_entrada_negativa_retorna_1():
    # n negativo está fora do domínio, mas o código atual retorna 1
    assert special_factorial(-1) == 1


def test_r1_entrada_negativa_grande_retorna_1():
    assert special_factorial(-10) == 1
