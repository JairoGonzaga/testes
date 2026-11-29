import pytest
from alvo import modp


# R1 — Retorna 2^n modulo p (exemplos da docstring)

def test_r1_exemplo_3_mod_5():
    # 2^3 = 8; 8 mod 5 = 3
    assert modp(3, 5) == 3


def test_r1_exemplo_1101_mod_101():
    assert modp(1101, 101) == 2


def test_r1_exemplo_expoente_zero_retorna_1():
    # 2^0 = 1; 1 mod 101 = 1
    assert modp(0, 101) == 1


def test_r1_exemplo_3_mod_11():
    # 2^3 = 8; 8 mod 11 = 8
    assert modp(3, 11) == 8


def test_r1_exemplo_100_mod_101():
    assert modp(100, 101) == 1


# R1 — Valores-limite de n

def test_r1_expoente_um():
    # 2^1 = 2; 2 mod 5 = 2
    assert modp(1, 5) == 2


def test_r1_expoente_zero_com_modulo_dois():
    # 2^0 = 1; 1 mod 2 = 1
    assert modp(0, 2) == 1


def test_r1_resultado_menor_que_modulo():
    # O resultado deve estar sempre no intervalo [0, p)
    for n in range(0, 50):
        for p in (3, 7, 13):
            r = modp(n, p)
            assert 0 <= r < p


def test_r1_potencia_exata_menor_que_modulo():
    # 2^4 = 16; 16 < 17, portanto o resultado é o próprio 16
    assert modp(4, 17) == 16


def test_r1_potencia_igual_ao_modulo_resulta_zero():
    # 2^3 = 8; 8 mod 8 = 0
    assert modp(3, 8) == 0


def test_r1_expoente_grande_sem_overflow():
    # Deve calcular corretamente mesmo para expoentes grandes
    # 2^1000 mod 1000000007 calculado independentemente via pow
    assert modp(1000, 1000000007) == pow(2, 1000, 1000000007)


def test_r1_modulo_grande_expoente_grande():
    assert modp(10**6, 10**9 + 7) == pow(2, 10**6, 10**9 + 7)
