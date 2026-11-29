import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, retornada como string binária.

def test_r1_exemplo_1000_soma_1_retorna_1():
    # Exemplo da especificação: N = 1000 -> soma dos dígitos = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_150_soma_6_retorna_110():
    # Exemplo da especificação: N = 150 -> soma dos dígitos = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_147_soma_12_retorna_1100():
    # Exemplo da especificação: N = 147 -> soma dos dígitos = 12 -> "1100"
    assert solve(147) == "1100"


def test_r1_fronteira_inferior_zero_retorna_0():
    # Fronteira inferior do domínio (0 ≤ N): soma dos dígitos de 0 é 0 -> "0"
    assert solve(0) == "0"


def test_r1_fronteira_superior_10000_soma_1_retorna_1():
    # Fronteira superior do domínio (N ≤ 10000): soma dos dígitos de 10000 é 1 -> "1"
    assert solve(10000) == "1"


def test_r1_um_digito_soma_igual_ao_proprio_digito():
    # Caso de um dígito: soma = o próprio dígito, convertido para binário
    assert solve(5) == "101"


def test_r1_soma_potencia_de_dois_sem_zeros_a_direita():
    # N = 9999 -> soma = 36 -> "100100"
    assert solve(9999) == "100100"


def test_r1_resultado_e_string_de_binario():
    # Saída deve ser string composta somente por '0' e '1'
    resultado = solve(147)
    assert isinstance(resultado, str)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


def test_r1_soma_que_gera_binario_com_zeros_internos():
    # N = 1009 -> soma = 10 -> "1010"
    assert solve(1009) == "1010"


def test_r1_soma_um_digito_maior_que_um():
    # N = 3 -> soma = 3 -> "11"
    assert solve(3) == "11"
