import pytest
from alvo import solve


# R1: retorna a soma dos dígitos de N em binário (string sem prefixo "0b")

# --- Exemplos da especificação ---

def test_r1_exemplo_1000_soma_1_retorna_1():
    assert solve(1000) == "1"


def test_r1_exemplo_150_soma_6_retorna_110():
    assert solve(150) == "110"


def test_r1_exemplo_147_soma_12_retorna_1100():
    assert solve(147) == "1100"


# --- Caminho de zero: str(0) -> soma 0 -> bin(0) = "0b0" -> "0" ---

def test_r1_zero_retorna_0():
    assert solve(0) == "0"


# --- Valores-limite do domínio (0 ≤ N ≤ 10000) ---

def test_r1_limite_inferior_zero_retorna_0():
    assert solve(0) == "0"


def test_r1_limite_inferior_um_retorna_1():
    assert solve(1) == "1"


def test_r1_limite_superior_10000_retorna_1():
    # soma dos dígitos de 10000 = 1
    assert solve(10000) == "1"


def test_r1_um_abaixo_do_limite_superior_9999():
    # soma = 36 -> "100100"
    assert solve(9999) == "100100"


# --- Números de um único dígito (cada dígito 1..9) ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, "1"),
        (2, "10"),
        (3, "11"),
        (4, "100"),
        (5, "101"),
        (6, "110"),
        (7, "111"),
        (8, "1000"),
        (9, "1001"),
    ],
)
def test_r1_digito_unico(n, esperado):
    assert solve(n) == esperado


# --- Potências de 10: soma de dígitos = 1 ---

@pytest.mark.parametrize("n", [10, 100, 1000])
def test_r1_potencias_de_10_retornam_1(n):
    assert solve(n) == "1"


# --- Soma de dígitos em potências de 2 (cobre diferentes comprimentos de binário) ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (11, "10"),     # 1+1 = 2
        (19, "1010"),   # 1+9 = 10
        (99, "10010"),  # 9+9 = 18
        (999, "11011"), # 27
        (5000, "101"),  # 5
    ],
)
def test_r1_multiplos_digitos(n, esperado):
    assert solve(n) == esperado


# --- Saída é string de binário sem prefixo ---

@pytest.mark.parametrize("n", [0, 1, 7, 150, 147, 1000, 9999, 10000])
def test_r1_saida_e_string_binaria_sem_prefixo(n):
    resultado = solve(n)
    assert isinstance(resultado, str)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}
    assert not resultado.startswith("0b")
