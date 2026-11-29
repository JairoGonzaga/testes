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
# R1 — Caminhos do código: laço for com range(n)
# ---------------------------------------------------------------------------

def test_r1_laco_zero_iteracoes_retorna_1_mod_p():
    # n = 0: range vazio, retorna ret = 1 (sem reduzir módulo p)
    assert modp(0, 2) == 1


def test_r1_laco_zero_iteracoes_p_1_retorna_1():
    # Caso limite: p = 1, mesmo com n = 0 o código devolve 1 (não 0)
    assert modp(0, 1) == 1


def test_r1_laco_uma_iteracao():
    assert modp(1, 5) == 2


def test_r1_laco_duas_iteracoes():
    assert modp(2, 5) == 4


def test_r1_laco_reducao_ocorre_na_iteracao():
    # 2^3 = 8, mod 5 = 3 — redução acontece dentro do laço
    assert modp(3, 5) == 3


def test_r1_laco_resultado_zero_quando_p_divide_potencia():
    # p = 2: 2^n mod 2 = 0 para n >= 1
    assert modp(1, 2) == 0
    assert modp(5, 2) == 0


def test_r1_laco_potencia_igual_ao_modulo_retorna_zero():
    # 2^3 = 8 = p -> resto 0
    assert modp(3, 8) == 0


def test_r1_laco_potencia_um_abaixo_do_modulo():
    # 2^3 = 8, p = 9 -> resto 8 (limite superior do resto)
    assert modp(3, 9) == 8


def test_r1_laco_resto_maximo_p_minus_1_em_primo():
    # 2^n mod 7 cicla 2,4,1; verifica valor exato
    assert modp(1, 7) == 2
    assert modp(2, 7) == 4
    assert modp(3, 7) == 1


def test_r1_laco_valores_grandes_de_n():
    assert modp(1000, 1000003) == pow(2, 1000, 1000003)


def test_r1_laco_potencia_grande_p_grande():
    assert modp(64, 10**9 + 7) == pow(2, 64, 10**9 + 7)


# ---------------------------------------------------------------------------
# R1 — Valores-limite de p
# ---------------------------------------------------------------------------

def test_r1_p_igual_a_2_limite_inferior_util():
    assert modp(10, 2) == 0


def test_r1_p_igual_a_1_sempre_retorna_zero_para_n_positivo():
    # Quando n >= 1, ret = (2*1) % 1 = 0 e permanece 0
    assert modp(1, 1) == 0
    assert modp(10, 1) == 0


def test_r1_p_igual_a_1_n_zero_retorna_1():
    # Caminho sem laço: retorna 1 mesmo com p = 1
    assert modp(0, 1) == 1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de n (fronteira 0 / 1)
# ---------------------------------------------------------------------------

def test_r1_n_fronteira_0_versus_1():
    assert modp(0, 7) == 1
    assert modp(1, 7) == 2


def test_r1_n_pequeno_consistente_com_potencia():
    for n in range(0, 20):
        assert modp(n, 1000) == pow(2, n, 1000)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_nao_executa_laco_retorna_1():
    # range(negativo) é vazio: retorna 1 sem reduzir módulo
    assert modp(-1, 5) == 1
    assert modp(-100, 101) == 1


def test_r1_p_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_com_n_zero_nao_levanta_erro():
    # Sem iteração, a operação de módulo nunca é executada
    assert modp(0, 0) == 1


def test_r1_p_negativo_com_n_positivo():
    # Python: (2*ret) % p com p negativo produz resultado não positivo
    assert modp(1, -5) == 2 % -5
    assert modp(3, -5) == 8 % -5


def test_r1_p_negativo_com_n_zero_retorna_1():
    assert modp(0, -5) == 1


def test_r1_tipos_inteiros_grandes_nao_estouram():
    assert modp(10**4, 10**9 + 7) == pow(2, 10**4, 10**9 + 7)
