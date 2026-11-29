import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, convertida para string binária.

def test_r1_exemplo_n_1000_retorna_1():
    # soma dos dígitos = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_retorna_110():
    # soma dos dígitos = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_n_147_retorna_1100():
    # soma dos dígitos = 12 -> "1100"
    assert solve(147) == "1100"


def test_r1_retorna_string():
    assert isinstance(solve(147), str)


def test_r1_resultado_contem_apenas_0_e_1():
    resultado = solve(9999)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


# R1 — Valores-limite do intervalo 0 ≤ N ≤ 10000.

def test_r1_limite_inferior_n_0_retorna_0():
    # soma dos dígitos de 0 = 0 -> bin(0) = "0b0" -> "0"
    assert solve(0) == "0"


def test_r1_limite_inferior_n_1_retorna_1():
    assert solve(1) == "1"


def test_r1_limite_superior_n_10000_retorna_1():
    # soma dos dígitos de 10000 = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_logo_abaixo_do_limite_superior_n_9999():
    # soma dos dígitos de 9999 = 36 -> bin(36) = "100100"
    assert solve(9999) == "100100"


def test_r1_logo_acima_do_limite_superior_n_10001():
    # soma dos dígitos de 10001 = 2 -> "10"
    assert solve(10001) == "10"


# R1 — Caminhos de conversão: soma de 1 dígito, potências de 2, zeros internos.

def test_r1_soma_um_digito_um_retorna_1():
    assert solve(10) == "1"


def test_r1_soma_dois_retorna_10():
    assert solve(2) == "10"


def test_r1_soma_tres_retorna_11():
    assert solve(3) == "11"


def test_r1_soma_oito_retorna_1000():
    assert solve(8) == "1000"


def test_r1_soma_nove_retorna_1001():
    assert solve(9) == "1001"


def test_r1_multiplos_zeros_nao_alteram_soma():
    # soma = 5 -> "101"
    assert solve(5000) == "101"
    assert solve(50005) == "1010"


def test_r1_numero_com_todos_digitos_iguais():
    # 1111 -> soma 4 -> "100"
    assert solve(1111) == "100"


def test_r1_numero_de_um_digito():
    assert solve(7) == "111"


def test_r1_soma_que_gera_multiplos_bits():
    # 999 -> soma 27 -> bin(27) = "11011"
    assert solve(999) == "11011"


# R1 — Entradas fora do domínio (negativas): comportamento atual preservado.

def test_r1_entrada_negativa_comportamento_atual():
    # str(-5) = "-5": o sinal '-' gera int() ValueError no código atual
    with pytest.raises(ValueError):
        solve(-5)


def test_r1_entrada_negativa_grande_comportamento_atual():
    with pytest.raises(ValueError):
        solve(-1000)
