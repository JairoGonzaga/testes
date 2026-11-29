import pytest
from alvo import solve


# R1 — Soma dos dígitos de N, convertida para string binária (sem prefixo "0b").

# --- Exemplos da docstring ---

def test_r1_exemplo_n_1000_soma_1_retorna_1():
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_soma_6_retorna_110():
    assert solve(150) == "110"


def test_r1_exemplo_n_147_soma_12_retorna_1100():
    assert solve(147) == "1100"


# --- Valores-limite do intervalo 0 ≤ N ≤ 10000 ---

def test_r1_limite_inferior_n_0_retorna_0():
    # bin(0)[2:] == "0"
    assert solve(0) == "0"


def test_r1_limite_inferior_n_1_retorna_1():
    assert solve(1) == "1"


def test_r1_limite_superior_n_10000_retorna_1():
    # soma dos dígitos: 1 + 0 + 0 + 0 + 0 = 1
    assert solve(10000) == "1"


def test_r1_limite_superior_menos_1_n_9999_retorna_binario_de_36():
    # soma dos dígitos: 9*4 = 36 -> "100100"
    assert solve(9999) == "100100"


# --- Casos de um único dígito (0 a 9) ---

@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, "0"),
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
def test_r1_um_digito_soma_e_o_proprio_valor_em_binario(n, esperado):
    assert solve(n) == esperado


# --- Somas que resultam em potências de 2 e fronteiras de bits ---



# --- Zeros internos e à esquerda da representação decimal não alteram a soma ---



# --- Formato de saída: string, sem prefixo "0b", apenas 0 e 1 ---

def test_r1_saida_e_string():
    assert isinstance(solve(147), str)


def test_r1_saida_nao_contem_prefixo_0b():
    assert not solve(147).startswith("0b")


def test_r1_saida_contem_apenas_digitos_binarios():
    resultado = solve(9876)
    assert resultado != ""
    assert set(resultado) <= {"0", "1"}


# --- Entradas fora do domínio (N < 0 ou N > 10000) ---
# O código atual não valida o domínio: str(N) com sinal '-' gera int('-') -> ValueError.

def test_r1_entrada_negativa_levanta_value_error():
    with pytest.raises(ValueError):
        solve(-1)


def test_r1_entrada_negativa_grande_levanta_value_error():
    with pytest.raises(ValueError):
        solve(-10000)


def test_r1_acima_do_limite_superior_ainda_calcula():
    # Sem validação explícita: 10001 -> soma 2 -> "10"
    assert solve(10001) == "10"


def test_r1_entrada_nao_inteira_levanta_value_error():
    # str(1.5) == "1.5" -> int(".") falha
    with pytest.raises(ValueError):
        solve(1.5)
