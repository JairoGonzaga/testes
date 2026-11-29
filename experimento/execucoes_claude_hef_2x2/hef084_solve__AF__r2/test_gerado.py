import pytest
from alvo import solve


# R1 — Soma dos dígitos de N retornada como string binária

def test_r1_exemplo_1000_retorna_1():
    # Soma dos dígitos de 1000 = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_150_retorna_110():
    # Soma dos dígitos de 150 = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_147_retorna_1100():
    # Soma dos dígitos de 147 = 12 -> "1100"
    assert solve(147) == "1100"


def test_r1_limite_inferior_zero_retorna_0():
    # N = 0 está no domínio (0 ≤ N ≤ 10000); soma dos dígitos = 0 -> "0"
    assert solve(0) == "0"


def test_r1_limite_superior_10000_retorna_1():
    # N = 10000 é o limite superior; soma dos dígitos = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_um_digito_retorna_binario_do_proprio_digito():
    # Soma de um único dígito d = d, convertido para binário
    assert solve(7) == "111"
    assert solve(5) == "101"


def test_r1_resultado_e_string_de_binario():
    # Saída deve ser uma string composta apenas por '0' e '1'
    resultado = solve(9999)
    assert isinstance(resultado, str)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


def test_r1_soma_9999_retorna_100100():
    # Soma dos dígitos de 9999 = 36 -> "100100"
    assert solve(9999) == "100100"


def test_r1_soma_que_resulta_em_potencia_de_dois():
    # 8 = 1000 em binário; N = 80 tem soma de dígitos 8
    assert solve(80) == "1000"
