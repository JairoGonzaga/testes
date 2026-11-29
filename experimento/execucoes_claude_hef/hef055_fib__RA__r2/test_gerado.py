import pytest

from alvo import fib


# R1 - Valores da docstring (fib(10)=55, fib(1)=1, fib(8)=21)

def test_r1_docstring_fib_10_eh_55():
    assert fib(10) == 55


def test_r1_docstring_fib_1_eh_1():
    assert fib(1) == 1


def test_r1_docstring_fib_8_eh_21():
    assert fib(8) == 21


# R1 - Caminho if n == 0 (valor-limite inferior, lado verdadeiro)

def test_r1_caminho_n_igual_a_0_retorna_0():
    assert fib(0) == 0


# R1 - Caminho if n == 0 falso e if n == 1 verdadeiro (fronteira 1)

def test_r1_caminho_n_igual_a_1_retorna_1_sem_recursao():
    assert fib(1) == 1


# R1 - Caminho recursivo (n >= 2): fronteira logo acima do segundo if

def test_r1_caminho_recursivo_n_igual_a_2_retorna_1():
    assert fib(2) == 1


def test_r1_caminho_recursivo_n_igual_a_3_retorna_2():
    assert fib(3) == 2


def test_r1_caminho_recursivo_n_igual_a_4_retorna_3():
    assert fib(4) == 3


def test_r1_caminho_recursivo_n_igual_a_5_retorna_5():
    assert fib(5) == 5


def test_r1_caminho_recursivo_n_igual_a_6_retorna_8():
    assert fib(6) == 8


def test_r1_caminho_recursivo_n_igual_a_7_retorna_13():
    assert fib(7) == 13


def test_r1_caminho_recursivo_n_igual_a_9_retorna_34():
    assert fib(9) == 34


def test_r1_caminho_recursivo_n_igual_a_11_retorna_89():
    assert fib(11) == 89


def test_r1_caminho_recursivo_n_igual_a_12_retorna_144():
    assert fib(12) == 144


def test_r1_caminho_recursivo_n_igual_a_15_retorna_610():
    assert fib(15) == 610


# R1 - Sequencia completa dos primeiros termos (regressao de todo o intervalo)

def test_r1_sequencia_dos_primeiros_20_termos():
    esperados = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233,
                 377, 610, 987, 1597, 2584, 4181]
    assert [fib(i) for i in range(20)] == esperados


# R1 - Relacao de recorrencia fib(n) = fib(n-1) + fib(n-2) para n >= 2

@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8, 9, 10])
def test_r1_recorrencia_vale_para_n_maior_ou_igual_a_2(n):
    assert fib(n) == fib(n - 1) + fib(n - 2)


# R1 - Entradas invalidas: o codigo nao as trata explicitamente.
# Fixa o comportamento atual: n negativo nao e tratado e leva a recursao
# sem caso base, o que resulta em RecursionError.

def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


def test_r1_entrada_negativa_grande_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fib(-5)
