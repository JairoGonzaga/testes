import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, retornada como string binária.

def test_r1_exemplo_1000_soma_1():
    # Soma dos dígitos de 1000 = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_150_soma_6():
    # Soma dos dígitos de 150 = 1 + 5 + 0 = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_147_soma_12():
    # Soma dos dígitos de 147 = 1 + 4 + 7 = 12 -> "1100"
    assert solve(147) == "1100"


def test_r1_limite_inferior_zero():
    # N = 0 (limite inferior): soma dos dígitos = 0 -> "0"
    assert solve(0) == "0"


def test_r1_limite_superior_10000():
    # N = 10000 (limite superior): soma dos dígitos = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_um_digito_resulta_em_binario_do_proprio_digito():
    # N = 9: soma = 9 -> "1001"
    assert solve(9) == "1001"


def test_r1_soma_potencia_de_dois():
    # N = 8: soma = 8 -> "1000"
    assert solve(8) == "1000"


def test_r1_resultado_e_string_de_binario():
    # Saída deve ser uma string composta apenas por '0' e '1'
    resultado = solve(147)
    assert isinstance(resultado, str)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


def test_r1_todos_digitos_iguais_zero_retorna_zero():
    # N = 0000 não é entrada distinta; usa-se o limite N = 0 já coberto acima.
    # Aqui: N = 10 -> soma = 1 -> "1"
    assert solve(10) == "1"


def test_r1_soma_com_muitos_digitos():
    # N = 9999: soma = 36 -> "100100"
    assert solve(9999) == "100100"
