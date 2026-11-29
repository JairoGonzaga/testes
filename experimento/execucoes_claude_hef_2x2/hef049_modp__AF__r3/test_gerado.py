import pytest
from alvo import modp


# R1 — Retorna 2^n mod p, conforme exemplos da docstring

def test_r1_exemplo_3_mod_5():
    # 2^3 = 8; 8 mod 5 = 3
    assert modp(3, 5) == 3


def test_r1_exemplo_1101_mod_101():
    # Caso de exponente grande: resultado deve ser 2
    assert modp(1101, 101) == 2


def test_r1_exemplo_0_mod_101():
    # 2^0 = 1; 1 mod 101 = 1
    assert modp(0, 101) == 1


def test_r1_exemplo_3_mod_11():
    # 2^3 = 8; 8 mod 11 = 8
    assert modp(3, 11) == 8


def test_r1_exemplo_100_mod_101():
    # 2^100 mod 101 = 1 (pequeno teorema de Fermat)
    assert modp(100, 101) == 1


def test_r1_resultado_sempre_menor_que_p():
    # O resultado de um módulo p deve estar em [0, p)
    for n in range(0, 20):
        for p in (2, 3, 5, 7, 11, 101):
            r = modp(n, p)
            assert 0 <= r < p


def test_r1_expoente_zero_retorna_um_para_p_maior_que_um():
    # 2^0 = 1; para p > 1, 1 mod p = 1
    for p in (2, 3, 5, 101, 1000003):
        assert modp(0, p) == 1


def test_r1_expoente_um_retorna_dois_mod_p():
    # 2^1 = 2; para p > 2, 2 mod p = 2
    for p in (3, 5, 11, 101):
        assert modp(1, p) == 2


def test_r1_valor_grande_de_n_sem_overflow():
    # Exponenciação modular deve lidar com n grande sem estouro
    result = modp(10**6, 1000000007)
    assert 0 <= result < 1000000007
