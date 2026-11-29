"""Testes de regressão para modp (2^n mod p).

Fixam o comportamento atual do código em produção.
"""
import pytest

from alvo import modp


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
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
# R1 — Caminho do laço: n = 0 não executa o corpo (retorna 1 mesmo com p = 1)
# ---------------------------------------------------------------------------

def test_r1_n_zero_nao_executa_laco_retorna_1():
    assert modp(0, 1) == 1


def test_r1_n_zero_com_p_grande():
    assert modp(0, 10**9 + 7) == 1


def test_r1_n_um_retorna_2_quando_p_maior_que_2():
    assert modp(1, 3) == 2


def test_r1_n_um_com_p_2_retorna_0():
    # Limite: 2 % 2 == 0
    assert modp(1, 2) == 0


def test_r1_n_um_com_p_1_retorna_0():
    # Limite: (2 * 1) % 1 == 0
    assert modp(1, 1) == 0


# ---------------------------------------------------------------------------
# R1 — Limites do módulo: p = 1 sempre zera após pelo menos uma iteração
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 5, 100])
def test_r1_p_um_retorna_zero_para_n_positivo(n):
    assert modp(n, 1) == 0


def test_r1_p_dois_potencias():
    # 2^n mod 2 == 0 para n >= 1
    assert modp(10, 2) == 0


# ---------------------------------------------------------------------------
# R1 — Valores-limite do próprio módulo (ret % p ao redor de p)
# ---------------------------------------------------------------------------

def test_r1_resultado_menor_que_p_potencia_exata():
    # 2^4 = 16; 16 % 8 == 0
    assert modp(4, 8) == 0


def test_r1_resultado_um_abaixo_do_modulo():
    # 2^3 = 8; 8 % 9 == 8 (resultado = p - 1)
    assert modp(3, 9) == 8


def test_r1_resultado_igual_a_p_menos_um_com_p_primo():
    # 2^5 = 32; 32 % 11 == 10
    assert modp(5, 11) == 10


def test_r1_resultado_zero_quando_p_divide_potencia():
    # 2^6 = 64; 64 % 16 == 0
    assert modp(6, 16) == 0


# ---------------------------------------------------------------------------
# R1 — Grandes valores de n (laço longo, sem overflow por ser inteiro Python)
# ---------------------------------------------------------------------------

def test_r1_n_grande_com_p_pequeno():
    # 2^1000 mod 7: ciclo de período 3 -> 1000 % 3 == 1 -> 2^1 mod 7 = 2
    assert modp(1000, 7) == 2


def test_r1_n_grande_com_p_grande_primo():
    assert modp(1101, 10**9 + 7) == pow(2, 1101, 10**9 + 7)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual do código
# ---------------------------------------------------------------------------

def test_r1_p_zero_levanta_zero_division_quando_laco_executa():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_nao_levanta_quando_laco_nao_executa():
    # n == 0 nunca chega ao módulo, então retorna 1 sem erro
    assert modp(0, 0) == 1


def test_r1_n_negativo_nao_executa_laco_retorna_1():
    # range(n) com n < 0 é vazio: comportamento atual
    assert modp(-1, 5) == 1


def test_r1_n_negativo_grande_retorna_1():
    assert modp(-100, 101) == 1


def test_r1_p_negativo_com_n_positivo():
    # Python: (2*1) % -5 == -3
    assert modp(1, -5) == -3


def test_r1_p_negativo_com_n_zero():
    assert modp(0, -5) == 1
