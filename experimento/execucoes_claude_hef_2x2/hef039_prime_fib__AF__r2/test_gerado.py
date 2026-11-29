import pytest

from alvo import prime_fib


# R1 — prime_fib(n) retorna o n-ésimo número que é, simultaneamente,
# um número de Fibonacci e um número primo (contagem a partir de 1).
# Sequência resultante: 2, 3, 5, 13, 89, ...


def test_r1_primeiro_fibonacci_primo_e_2():
    assert prime_fib(1) == 2


def test_r1_segundo_fibonacci_primo_e_3():
    assert prime_fib(2) == 3


def test_r1_terceiro_fibonacci_primo_e_5():
    assert prime_fib(3) == 5


def test_r1_quarto_fibonacci_primo_e_13():
    assert prime_fib(4) == 13


def test_r1_quinto_fibonacci_primo_e_89():
    assert prime_fib(5) == 89


def test_r1_resultado_e_inteiro():
    assert isinstance(prime_fib(1), int)
    assert isinstance(prime_fib(3), int)


def test_r1_resultado_e_fibonacci_e_primo_para_entradas_da_docstring():
    # Verifica a propriedade definidora sobre os valores documentados.
    fibonacci_primos = {2, 3, 5, 13, 89}
    for n in range(1, 6):
        assert prime_fib(n) in fibonacci_primos


def test_r1_sequencia_e_estritamente_crescente():
    valores = [prime_fib(n) for n in range(1, 6)]
    assert valores == sorted(valores)
    assert len(set(valores)) == len(valores)
