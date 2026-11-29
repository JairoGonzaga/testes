import pytest
from alvo import solve


# R1: retorna a soma dos dígitos de N, em binário (sem prefixo "0b"), como string.

# --- Exemplos da docstring ---

def test_r1_exemplo_n_1000_soma_1_retorna_1():
    # 1+0+0+0 = 1 -> "1"
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_soma_6_retorna_110():
    # 1+5+0 = 6 -> "110"
    assert solve(150) == "110"


def test_r1_exemplo_n_147_soma_12_retorna_1100():
    # 1+4+7 = 12 -> "1100"
    assert solve(147) == "1100"


# --- Valores-limite do domínio 0 <= N <= 10000 ---

def test_r1_limite_inferior_n_0_retorna_zero_binario():
    # soma dos dígitos de 0 é 0; bin(0) = "0b0" -> "0"
    assert solve(0) == "0"


def test_r1_limite_inferior_n_1_retorna_1():
    assert solve(1) == "1"


def test_r1_limite_superior_n_10000_retorna_1():
    # 1+0+0+0+0 = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_logo_abaixo_do_limite_superior_n_9999():
    # 9+9+9+9 = 36 -> bin(36) = "100100"
    assert solve(9999) == "100100"


def test_r1_logo_acima_do_limite_inferior_n_2():
    assert solve(2) == "10"


# --- Caminhos do laço: um dígito, múltiplos dígitos, zeros internos ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, "1"),       # soma 1
        (2, "10"),      # soma 2
        (3, "11"),      # soma 3
        (4, "100"),     # soma 4
        (5, "101"),     # soma 5
        (7, "111"),     # soma 7
        (8, "1000"),    # soma 8
        (9, "1001"),    # soma 9
    ],
)
def test_r1_um_digito_retorna_binario_do_proprio_digito(n, esperado):
    assert solve(n) == esperado


def test_r1_dois_digitos_soma_binario():
    # 1+0 = 1 para N=10
    assert solve(10) == "1"


def test_r1_zeros_internos_nao_alteram_soma():
    # 1+0+0+1 = 2 -> "10"
    assert solve(1001) == "10"


def test_r1_todos_digitos_iguais_a_nove_soma_grande():
    # 9+9 = 18 -> bin(18) = "10010"
    assert solve(99) == "10010"


def test_r1_potencia_de_dez_soma_1():
    for n in (10, 100, 1000, 10000):
        assert solve(n) == "1"


# --- Caminhos de conversão binária: somas que geram diferentes tamanhos ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (19, "1010"),     # 1+9 = 10
        (39, "1100"),     # 3+9 = 12
        (59, "1110"),     # 5+9 = 14
        (79, "10000"),    # 7+9 = 16
        (99, "10010"),    # 9+9 = 18
        (9999, "100100"), # 9*4 = 36
    ],
)
def test_r1_somas_de_varios_tamanhos_binarios(n, esperado):
    assert solve(n) == esperado


# --- Formato da saída: string, sem prefixo "0b" ---

def test_r1_saida_e_string():
    assert isinstance(solve(147), str)


def test_r1_saida_nao_contem_prefixo_0b():
    assert not solve(147).startswith("0b")


def test_r1_saida_contem_apenas_digitos_binarios():
    resultado = solve(9876)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


def test_r1_zero_retorna_string_zero_nao_vazia():
    resultado = solve(0)
    assert resultado == "0"
    assert len(resultado) == 1


# --- Entradas fora do domínio: comportamento atual do código ---

def test_r1_fora_do_dominio_negativo_levanta_erro():
    # str(-5) inclui "-", int("-") levanta ValueError
    with pytest.raises(ValueError):
        solve(-5)


def test_r1_fora_do_dominio_acima_do_limite_ainda_calcula():
    # 10001 -> 1+0+0+0+1 = 2 -> "10"; o código não restringe o domínio
    assert solve(10001) == "10"
