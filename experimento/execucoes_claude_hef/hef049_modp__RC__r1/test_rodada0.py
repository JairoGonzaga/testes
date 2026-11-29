"""Testes de regressão para modp (2^n mod p).

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado deve fazer algum destes testes falhar.
"""

import pytest

from alvo import modp


# R1 — Exemplos da docstring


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


# R1 — Laço for: caminhos com n = 0, 1, 2 (limite inferior do laço)


def test_r1_n_zero_retorna_1_módulo_p():
    # Laço não executa: retorno é 1 (sem reduzir módulo p)
    assert modp(0, 2) == 1


def test_r1_n_zero_com_p_1_retorna_1():
    # Caso limite: 1 % 1 não é aplicado porque o laço não roda
    assert modp(0, 1) == 1


def test_r1_n_um_retorna_2_mod_p():
    assert modp(1, 101) == 2


def test_r1_n_dois_retorna_4_mod_p():
    assert modp(2, 101) == 4


def test_r1_n_um_com_p_2_retorna_0():
    # 2 % 2 == 0
    assert modp(1, 2) == 0


def test_r1_n_um_com_p_1_retorna_0():
    # 2 % 1 == 0
    assert modp(1, 1) == 0


# R1 — Redução modular: valores em que o resultado intermediário ultrapassa p


def test_r1_reducao_ocorre_quando_2_ret_excede_p():
    # 2^4 = 16; módulo 5 -> 1
    assert modp(4, 5) == 1


def test_r1_reducao_iterativa_potencia_de_2_mod_7():
    # Ciclo de 2^n mod 7: 1,2,4,1,2,4,...
    assert modp(3, 7) == 1
    assert modp(4, 7) == 2
    assert modp(5, 7) == 4
    assert modp(6, 7) == 1


def test_r1_resultado_sempre_menor_que_p():
    for n in range(0, 40):
        for p in (3, 5, 7, 11, 101):
            assert 0 <= modp(n, p) < p


def test_r1_p_igual_2_resultado_zero_para_n_maior_que_zero():
    for n in range(1, 20):
        assert modp(n, 2) == 0


def test_r1_p_igual_2_n_zero_retorna_1():
    # Laço não roda, resultado 1 mesmo com p = 2
    assert modp(0, 2) == 1


# R1 — Valores grandes de n (limite de desempenho e corretude)


def test_r1_n_grande_100_mod_101():
    assert modp(100, 101) == 1


def test_r1_n_grande_1101_mod_101():
    assert modp(1101, 101) == 2


def test_r1_n_grande_1000_mod_1000003():
    assert modp(1000, 1000003) == 2 ** 1000 % 1000003


def test_r1_n_grande_compara_com_pow_builtin():
    # Valor de referência fixado: pow(2, 500, 997)
    assert modp(500, 997) == pow(2, 500, 997)


# R1 — Entradas inválidas / limites de p


def test_r1_p_zero_levanta_zero_division_quando_laço_executa():
    # ret = (2*ret) % 0 -> ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_com_n_zero_retorna_1():
    # Laço não executa, nenhuma operação com p é feita
    assert modp(0, 0) == 1


def test_r1_n_negativo_retorna_1():
    # range(negativo) é vazio: retorno é 1
    assert modp(-1, 101) == 1


def test_r1_n_negativo_grande_retorna_1():
    assert modp(-1000, 7) == 1


def test_r1_p_negativo_com_n_um():
    # 2 % -5 em Python == -3
    assert modp(1, -5) == -3


def test_r1_p_negativo_com_n_zero():
    assert modp(0, -5) == 1


def test_r1_p_um_com_n_zero_retorna_1():
    assert modp(0, 1) == 1


def test_r1_p_um_com_n_positivo_retorna_0():
    for n in range(1, 10):
        assert modp(n, 1) == 0
