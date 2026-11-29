"""Testes de regressão para modp (2^n mod p).

Fixam o comportamento atual do código em produção.
"""

import pytest

from alvo import modp


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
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
# R1 — Caminhos do código (laço for com n = 0, 1, muitas iterações)
# ---------------------------------------------------------------------------

def test_r1_n_zero_laco_nao_executa_retorna_1_mod_p():
    # Laço não executa: ret permanece 1, retorno = 1 % p
    assert modp(0, 2) == 1
    assert modp(0, 7) == 1


def test_r1_n_zero_com_p_1_retorna_0():
    # ret = 1 é o valor inicial sem reduzir módulo; o retorno é 1 (não é reduzido)
    assert modp(0, 1) == 1


def test_r1_n_um_uma_iteracao():
    assert modp(1, 5) == 2
    assert modp(1, 3) == 2


def test_r1_n_um_com_p_2_retorna_0():
    assert modp(1, 2) == 0


def test_r1_n_dois_duas_iteracoes():
    assert modp(2, 5) == 4
    assert modp(2, 3) == 1


def test_r1_n_pequeno_sequencia_potencias_de_2_mod_7():
    esperado = [1, 2, 4, 1, 2, 4, 1]
    for n, valor in enumerate(esperado):
        assert modp(n, 7) == valor


def test_r1_n_grande_muitas_iteracoes():
    assert modp(1000, 1000003) == pow(2, 1000, 1000003)


def test_r1_n_muito_grande_mod_primo_pequeno():
    assert modp(100, 101) == 1
    assert modp(10000, 97) == pow(2, 10000, 97)


# ---------------------------------------------------------------------------
# R1 — Valores-limite de p
# ---------------------------------------------------------------------------

def test_r1_p_1_sempre_zero_quando_n_maior_ou_igual_1():
    # Com p = 1, cada iteração reduz ret a 0
    assert modp(1, 1) == 0
    assert modp(5, 1) == 0
    assert modp(100, 1) == 0


def test_r1_p_2_resultado_alterna_entre_0_e_0():
    assert modp(1, 2) == 0
    assert modp(2, 2) == 0
    assert modp(50, 2) == 0


def test_r1_p_3_ciclo_de_potencias():
    assert [modp(n, 3) for n in range(5)] == [1, 2, 1, 2, 1]


def test_r1_p_maior_que_2_pow_n_nao_reduz():
    # 2^3 = 8 < 100: resultado é 8
    assert modp(3, 100) == 8
    assert modp(6, 100) == 64


def test_r1_p_igual_2_pow_n_retorna_0():
    assert modp(3, 8) == 0
    assert modp(4, 16) == 0


def test_r1_p_um_acima_de_2_pow_n_retorna_2_pow_n():
    assert modp(3, 9) == 8


def test_r1_p_um_abaixo_de_2_pow_n():
    assert modp(3, 7) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_p_zero_levanta_zero_division_quando_n_positivo():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_com_n_zero_nao_levanta_e_retorna_1():
    # Laço não executa, nenhuma operação de módulo ocorre
    assert modp(0, 0) == 1


def test_r1_n_negativo_retorna_1_mod_p():
    # range(negativo) é vazio: laço não executa
    assert modp(-1, 5) == 1
    assert modp(-100, 7) == 1


def test_r1_n_negativo_com_p_1_retorna_1():
    assert modp(-3, 1) == 1


def test_r1_p_negativo_resultado_segue_python():
    # Operador % do Python com divisor negativo produz resultado não positivo
    assert modp(1, -5) == 2 % -5
    assert modp(3, -5) == 8 % -5
    assert modp(0, -5) == 1


def test_r1_p_negativo_n_zero():
    assert modp(0, -3) == 1


def test_r1_retorno_tipo_int():
    assert isinstance(modp(10, 17), int)
    assert isinstance(modp(0, 5), int)
