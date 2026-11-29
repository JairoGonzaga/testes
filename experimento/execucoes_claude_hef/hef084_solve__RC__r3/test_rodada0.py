import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, convertida para string binária.
# Exemplos da especificação.

def test_r1_exemplo_n_1000_retorna_1():
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_retorna_110():
    assert solve(150) == "110"


def test_r1_exemplo_n_147_retorna_1100():
    assert solve(147) == "1100"


# R1 — Limites do domínio (0 ≤ N ≤ 10000).

def test_r1_limite_inferior_zero_retorna_0():
    # soma dos dígitos de 0 é 0; bin(0)[2:] == "0"
    assert solve(0) == "0"


def test_r1_limite_superior_10000_retorna_1():
    # soma dos dígitos de 10000 é 1
    assert solve(10000) == "1"


def test_r1_um_digito_1_retorna_1():
    assert solve(1) == "1"


def test_r1_um_digito_2_retorna_10():
    assert solve(2) == "10"


def test_r1_um_digito_9_retorna_1001():
    assert solve(9) == "1001"


def test_r1_dez_soma_1_retorna_1():
    # 10 -> dígitos 1+0 = 1
    assert solve(10) == "1"


def test_r1_soma_exatamente_dez_retorna_1010():
    # 19 -> 1+9 = 10
    assert solve(19) == "1010"


def test_r1_soma_potencia_de_dois_retorna_100000():
    # 15 -> 1+5 = 6 ; 31 -> 3+1 = 4 ; 1024 -> 1+0+2+4 = 7 ; 
    # 2048 -> 2+0+4+8 = 14 ; 4096 -> 4+0+9+6 = 19
    # 7 + 9 + 0 = 16 -> "10000" ; garante soma 16 via 9007? usamos 79
    # 79 -> 7+9 = 16 -> "10000"
    assert solve(79) == "10000"


def test_r1_numeros_com_muitos_digitos_iguais_a_zero():
    # 1000000 fora do domínio; 1000 -> 1 ; 100 -> 1
    assert solve(100) == "1"


def test_r1_numero_com_todos_digitos_iguais():
    # 9999 -> 36 -> "100100"
    assert solve(9999) == "100100"


def test_r1_resultado_e_string():
    assert isinstance(solve(147), str)


def test_r1_resultado_contem_apenas_0_e_1():
    resultado = solve(9876)
    assert set(resultado) <= {"0", "1"}


def test_r1_sem_zeros_a_esquerda_exceto_zero():
    # bin(...)[2:] nunca produz zeros à esquerda para somas > 0
    assert solve(147)[0] == "1"
    assert solve(4)[0] == "1"


def test_r1_soma_zero_produz_string_zero():
    # única entrada com soma 0 no domínio é N = 0
    assert solve(0) == "0"


def test_r1_numero_com_zeros_intercalados():
    # 1020 -> 1+0+2+0 = 3 -> "11"
    assert solve(1020) == "11"


def test_r1_inteiro_grande_dentro_do_dominio():
    # 8888 -> 32 -> "100000"
    assert solve(8888) == "100000"
