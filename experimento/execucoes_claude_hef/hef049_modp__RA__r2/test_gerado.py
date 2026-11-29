"""Testes de regressão para modp (2^n mod p).

Fixam o comportamento atual do código em produção.
"""

import pytest

from alvo import modp


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_3_5():
    assert modp(3, 5) == 3


def test_r1_docstring_exemplo_1101_101():
    assert modp(1101, 101) == 2


def test_r1_docstring_exemplo_0_101():
    assert modp(0, 101) == 1


def test_r1_docstring_exemplo_3_11():
    assert modp(3, 11) == 8


def test_r1_docstring_exemplo_100_101():
    assert modp(100, 101) == 1


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: laço for executa 0 vezes (n == 0)
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_1_independente_de_p():
    assert modp(0, 2) == 1
    assert modp(0, 7) == 1
    assert modp(0, 1000000007) == 1


def test_r1_n_zero_com_p_1_retorna_1():
    # Código atual não reduz o valor inicial 1 módulo p quando n == 0.
    assert modp(0, 1) == 1


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: laço executa 1 vez (n == 1)
# ---------------------------------------------------------------------------

def test_r1_n_um_sem_reducao_quando_p_maior_que_2():
    assert modp(1, 5) == 2
    assert modp(1, 3) == 2


def test_r1_n_um_com_p_igual_a_2_reduz_para_0():
    assert modp(1, 2) == 0


def test_r1_n_um_com_p_1_reduz_para_0():
    assert modp(1, 1) == 0


# ---------------------------------------------------------------------------
# R1 - Valores-limite de p (fronteiras da operação módulo)
# ---------------------------------------------------------------------------

def test_r1_limite_p_igual_1_sempre_zero_para_n_positivo():
    for n in range(1, 10):
        assert modp(n, 1) == 0


def test_r1_limite_p_igual_2():
    # 2^n mod 2 == 0 para n >= 1
    assert modp(1, 2) == 0
    assert modp(2, 2) == 0
    assert modp(50, 2) == 0


def test_r1_limite_p_maior_que_2_power_n():
    # Quando 2^n < p o resultado é exatamente 2^n
    assert modp(3, 100) == 8
    assert modp(4, 17) == 16
    assert modp(5, 33) == 32


def test_r1_limite_p_igual_2_power_n():
    # 2^n mod 2^n == 0
    assert modp(3, 8) == 0
    assert modp(4, 16) == 0
    assert modp(10, 1024) == 0


def test_r1_limite_p_igual_2_power_n_mais_1():
    # 2^n mod (2^n + 1) == 2^n
    assert modp(3, 9) == 8
    assert modp(4, 17) == 16


def test_r1_limite_p_igual_2_power_n_menos_1():
    # 2^n mod (2^n - 1) == 1 para n >= 1
    assert modp(3, 7) == 1
    assert modp(4, 15) == 1
    assert modp(5, 31) == 1


# ---------------------------------------------------------------------------
# R1 - Valores grandes de n (laço longo e ausência de overflow)
# ---------------------------------------------------------------------------

def test_r1_n_grande_100_mod_101():
    assert modp(100, 101) == 1


def test_r1_n_grande_1101_mod_101():
    assert modp(1101, 101) == 2


def test_r1_n_grande_mod_primo_grande():
    assert modp(1000, 1000000007) == 688423210


def test_r1_n_muito_grande_mod_pequeno_primo():
    # Período de 2 mod 3 é 2: 2^n mod 3 alterna 2, 1
    assert modp(10000, 3) == 1
    assert modp(10001, 3) == 2


# ---------------------------------------------------------------------------
# R1 - Entradas com valores negativos
# (comportamento atual: range(n) com n < 0 não executa; retorna 1 % p não é aplicado)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_1():
    assert modp(-1, 5) == 1
    assert modp(-10, 7) == 1


def test_r1_n_negativo_com_p_1_retorna_1():
    # Mesmo comportamento de n == 0: valor inicial 1 não é reduzido.
    assert modp(-3, 1) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: p igual a zero gera ZeroDivisionError
# ---------------------------------------------------------------------------

def test_r1_p_zero_com_n_positivo_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_com_n_zero_retorna_1():
    # Laço não executa, nenhuma operação módulo ocorre.
    assert modp(0, 0) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: p negativo
# ---------------------------------------------------------------------------

def test_r1_p_negativo_com_n_zero_retorna_1():
    assert modp(0, -5) == 1


def test_r1_p_negativo_com_n_positivo_usa_semantica_python():
    # Em Python, x % p com p negativo produz resultado em (p, 0].
    assert modp(1, -5) == -3
    assert modp(3, -5) == -2


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno: inteiro
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    assert isinstance(modp(10, 7), int)
    assert isinstance(modp(0, 7), int)


# ---------------------------------------------------------------------------
# R1 - Consistência: propriedade 2^(a+b) mod p == (2^a mod p)*(2^b mod p) mod p
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a,b,p", [(3, 4, 11), (10, 5, 101), (7, 8, 13)])
def test_r1_propriedade_multiplicativa(a, b, p):
    assert modp(a + b, p) == (modp(a, p) * modp(b, p)) % p
