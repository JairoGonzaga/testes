import pytest

from alvo import prime_fib


# R1 — prime_fib(n) retorna o n-ésimo número que é, ao mesmo tempo,
# número de Fibonacci e número primo. Exemplos da docstring:
# 1 -> 2, 2 -> 3, 3 -> 5, 4 -> 13, 5 -> 89.


def test_r1_primeiro_elemento_e_2():
    assert prime_fib(1) == 2


def test_r1_segundo_elemento_e_3():
    assert prime_fib(2) == 3


def test_r1_terceiro_elemento_e_5():
    assert prime_fib(3) == 5


def test_r1_quarto_elemento_e_13():
    assert prime_fib(4) == 13


def test_r1_quinto_elemento_e_89():
    assert prime_fib(5) == 89


@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 2),
        (2, 3),
        (3, 5),
        (4, 13),
        (5, 89),
    ],
)
def test_r1_exemplos_da_docstring_parametrizados(n, esperado):
    assert prime_fib(n) == esperado


def test_r1_resultado_e_sempre_crescente():
    resultados = [prime_fib(i) for i in range(1, 6)]
    assert resultados == sorted(resultados)
    assert len(set(resultados)) == len(resultados)


def test_r1_resultados_sao_primos_e_fibonacci():
    def eh_primo(x):
        if x < 2:
            return False
        for d in range(2, int(x ** 0.5) + 1):
            if x % d == 0:
                return False
        return True

    def eh_fibonacci(x):
        def quadrado_perfeito(y):
            r = int(y ** 0.5)
            return r * r == y or (r + 1) * (r + 1) == y

        return quadrado_perfeito(5 * x * x + 4) or quadrado_perfeito(5 * x * x - 4)

    for i in range(1, 6):
        valor = prime_fib(i)
        assert eh_primo(valor), f"prime_fib({i}) = {valor} deveria ser primo"
        assert eh_fibonacci(valor), f"prime_fib({i}) = {valor} deveria ser Fibonacci"
