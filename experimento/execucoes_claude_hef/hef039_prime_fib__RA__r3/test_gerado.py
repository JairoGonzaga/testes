import pytest

from alvo import prime_fib


# R1 — Casos da docstring: o n-ésimo primo de Fibonacci


def test_r1_docstring_n1_retorna_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_retorna_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_retorna_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_retorna_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_retorna_89():
    assert prime_fib(5) == 89


# R1 — Sequência completa de valores para n crescente


def test_r1_n6_retorna_233():
    assert prime_fib(6) == 233


def test_r1_n7_retorna_1597():
    assert prime_fib(7) == 1597


def test_r1_n8_retorna_28657():
    assert prime_fib(8) == 28657


def test_r1_n9_retorna_514229():
    assert prime_fib(9) == 514229


def test_r1_n10_retorna_433494437():
    assert prime_fib(10) == 433494437


# R1 — Caminho do if: o retorno só ocorre quando n chega a zero,
# logo termos não primos não contam como ocorrência


def test_r1_termos_nao_primos_nao_decrementam_contador():
    # 0, 1, 1, 2(p), 3(p), 5(p): 1 é não primo e não deve ser contado
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3


def test_r1_resultado_e_sempre_primo_de_fibonacci():
    fib = [0, 1]
    while len(fib) < 40:
        fib.append(fib[-1] + fib[-2])
    primos_fib = [f for f in fib[2:] if f > 1 and all(f % k for k in range(2, int(f ** 0.5) + 1))]
    for n in range(1, 6):
        assert prime_fib(n) == primos_fib[n - 1]


# R1 — Valor-limite entre n=1 e n=2: resultado deve ser estritamente crescente


def test_r1_limite_crescimento_monotono_entre_1_e_2():
    assert prime_fib(2) > prime_fib(1)


def test_r1_limite_crescimento_monotono_entre_4_e_5():
    assert prime_fib(5) > prime_fib(4)


# R1 — Tipo do retorno


def test_r1_retorno_e_inteiro():
    assert isinstance(prime_fib(1), int)
    assert isinstance(prime_fib(5), int)


# R1 — Chamadas repetidas são determinísticas (sem estado global)


def test_r1_chamadas_repetidas_sao_deterministicas():
    assert prime_fib(4) == prime_fib(4) == 13
    assert prime_fib(1) == 2
    assert prime_fib(4) == 13
