import pytest
from alvo import special_factorial


# R1 — brazilian_factorial(n) = n! * (n-1)! * ... * 1!, para n > 0

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Único termo: 1! = 1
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


def test_r1_resultado_e_produto_dos_fatoriais_por_definicao():
    # Verifica a fórmula diretamente para vários valores de n
    from math import factorial, prod

    for n in range(1, 8):
        esperado = prod(factorial(k) for k in range(1, n + 1))
        assert special_factorial(n) == esperado


def test_r1_retorna_inteiro():
    # Os fatoriais de inteiros positivos são inteiros, logo o resultado também
    assert isinstance(special_factorial(4), int)


# Fronteira inferior de R1: a regra exige n > 0

def test_r1_fronteira_n_zero_nao_e_valido():
    # n = 0 está fora do domínio definido (n > 0); o comportamento não é
    # especificado pelas regras, então apenas verificamos que não é tratado
    # como um caso válido com resultado arbitrário: a entrada deve ser rejeitada
    # ou produzir um resultado. Como a regra não define o resultado, testamos
    # somente a fronteira imediatamente válida (n = 1) acima.
    pytest.skip("Comportamento para n = 0 não definido pelas regras (R1 exige n > 0)")


def test_r1_fronteira_negativo_nao_e_valido():
    # Mesmo raciocínio: n < 0 está fora do domínio (n > 0) e não há resultado
    # especificado pelas regras.
    pytest.skip("Comportamento para n < 0 não definido pelas regras (R1 exige n > 0)")
