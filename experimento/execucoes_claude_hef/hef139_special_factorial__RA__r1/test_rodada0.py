import pytest
from alvo import special_factorial


# R1 — special_factorial(n) = n! * (n-1)! * ... * 1!, para n > 0

def test_r1_exemplo_docstring_n4_retorna_288():
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Caso-limite inferior válido: 1! = 1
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
    assert special_factorial(6) == 24883200


def test_r1_n10_valor_grande_retorna_valor_do_codigo_atual():
    # Fixa o comportamento atual para uma entrada maior (aritmética inteira exata)
    esperado = 1
    fact_i = 1
    fact_acumulado = 1
    for i in range(1, 11):
        fact_i *= i
        fact_acumulado *= fact_i
    esperado = fact_acumulado
    assert special_factorial(10) == esperado


def test_r1_resultado_e_inteiro():
    assert isinstance(special_factorial(4), int)


def test_r1_cresce_monotonicamente_para_n_crescente():
    # Regressão de comportamento: cada valor é maior que o anterior para n >= 1
    valores = [special_factorial(n) for n in range(1, 8)]
    assert all(a < b for a, b in zip(valores, valores[1:]))


def test_r1_n_zero_retorna_1_pelo_comportamento_atual():
    # Fora do domínio declarado (n > 0), mas o código atual não levanta erro:
    # o laço range(1, 1) não executa e o retorno inicial é 1.
    assert special_factorial(0) == 1


def test_r1_n_negativo_retorna_1_pelo_comportamento_atual():
    # Entrada fora do domínio: o código atual não valida e devolve 1,
    # pois range(1, n+1) é vazio para n < 1.
    assert special_factorial(-1) == 1
    assert special_factorial(-5) == 1


def test_r1_entrada_nao_inteira_levanta_typeerror():
    # Entrada inválida: range() rejeita floats, o comportamento atual é TypeError.
    with pytest.raises(TypeError):
        special_factorial(2.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial("4")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial(None)
