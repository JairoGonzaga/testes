import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_n_1000_retorna_1():
    # soma dos dígitos de 1000 = 1 -> binário "1"
    assert solve(1000) == "1"


def test_r1_exemplo_n_150_retorna_110():
    # soma dos dígitos de 150 = 6 -> binário "110"
    assert solve(150) == "110"


def test_r1_exemplo_n_147_retorna_1100():
    # soma dos dígitos de 147 = 12 -> binário "1100"
    assert solve(147) == "1100"


# ---------------------------------------------------------------------------
# R1 - Valores-limite do domínio (0 ≤ N ≤ 10000)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_zero_retorna_0():
    # soma dos dígitos de 0 = 0 -> bin(0) = "0b0" -> "0"
    assert solve(0) == "0"


def test_r1_limite_inferior_um_retorna_1():
    # menor valor positivo
    assert solve(1) == "1"


def test_r1_limite_superior_10000_retorna_1():
    # soma dos dígitos de 10000 = 1 -> "1"
    assert solve(10000) == "1"


def test_r1_logo_abaixo_do_limite_superior_9999_retorna_36():
    # soma dos dígitos de 9999 = 36 -> bin(36) = "100100"
    assert solve(9999) == "100100"


def test_r1_logo_acima_do_limite_superior_10001_retorna_2():
    # fora da constraint, mas o código não valida: soma = 2 -> "10"
    assert solve(10001) == "10"


# ---------------------------------------------------------------------------
# R1 - Caminhos de soma de dígitos (potências de 2 e fronteiras binárias)
# ---------------------------------------------------------------------------

def test_r1_soma_1_produz_binario_1():
    # N=10 -> soma 1 -> "1"
    assert solve(10) == "1"


def test_r1_soma_2_produz_binario_10():
    # N=11 -> soma 2 -> "10"
    assert solve(11) == "10"


def test_r1_soma_3_produz_binario_11():
    # N=111 -> soma 3 -> "11"
    assert solve(111) == "11"


def test_r1_soma_4_produz_binario_100():
    # N=22 -> soma 4 -> "100"
    assert solve(22) == "100"


def test_r1_soma_7_produz_binario_111():
    # N=16 -> soma 7 -> "111"
    assert solve(16) == "111"


def test_r1_soma_8_produz_binario_1000():
    # N=17 -> soma 8 -> "1000"
    assert solve(17) == "1000"


def test_r1_soma_15_produz_binario_1111():
    # N=69 -> soma 15 -> "1111"
    assert solve(69) == "1111"


def test_r1_soma_16_produz_binario_10000():
    # N=79 -> soma 16 -> "10000"
    assert solve(79) == "10000"


def test_r1_soma_maxima_de_4_digitos_9999_36():
    # N=9999 -> soma 36 -> "100100" (cobre o maior caso típico)
    assert solve(9999) == "100100"


# ---------------------------------------------------------------------------
# R1 - Dígitos repetidos e zeros internos
# ---------------------------------------------------------------------------

def test_r1_zeros_internos_nao_alteram_soma():
    # 1001 -> soma 2 -> "10"
    assert solve(1001) == "10"


def test_r1_todos_os_digitos_iguais_9():
    # 999 -> soma 27 -> bin(27) = "11011"
    assert solve(999) == "11011"


def test_r1_um_digito_unico_5():
    # N=5 -> soma 5 -> "101"
    assert solve(5) == "101"


def test_r1_um_digito_unico_9():
    # N=9 -> soma 9 -> "1001"
    assert solve(9) == "1001"


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno e formato
# ---------------------------------------------------------------------------

def test_r1_retorno_e_string():
    assert isinstance(solve(150), str)


def test_r1_retorno_contem_apenas_caracteres_binarios():
    resultado = solve(147)
    assert set(resultado) <= {"0", "1"}


def test_r1_retorno_sem_prefixo_0b():
    # o código remove o prefixo "0b" via [2:]
    assert not solve(150).startswith("0b")


def test_r1_retorno_zero_nao_e_vazio():
    # caso limite: soma 0 deve produzir "0", não ""
    assert solve(0) != ""
    assert solve(0) == "0"


# ---------------------------------------------------------------------------
# R1 - Comportamento com entradas fora do domínio/tipo (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_negativo_usa_digitos_da_representacao_textual():
    # str(-150) = "-150": o '-' gera ValueError em int('-')
    with pytest.raises(ValueError):
        solve(-150)


def test_r1_float_inteiro_gera_erro_de_conversao():
    # str(150.0) = "150.0": '.' gera ValueError em int('.')
    with pytest.raises(ValueError):
        solve(150.0)


def test_r1_none_gera_erro():
    # str(None) = "None": int('N') gera ValueError
    with pytest.raises(ValueError):
        solve(None)


def test_r1_string_numerica_gera_erro_de_tipo():
    # sum(int(i) for i in str("150")) funciona com string, mas o contrato
    # é inteiro; verifica o comportamento atual real
    assert solve("150") == "110"
