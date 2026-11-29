import pytest
from alvo import circular_shift


# ---------------------------------------------------------------------------
# R1 — Rotação circular dos dígitos (shift <= número de dígitos)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_shift_1():
    # Exemplo da docstring: circular_shift(12, 1) == "21"
    assert circular_shift(12, 1) == "21"


def test_r1_exemplo_docstring_shift_2_igual_tamanho():
    # Exemplo da docstring: circular_shift(12, 2) == "12"
    assert circular_shift(12, 2) == "12"


def test_r1_shift_zero_mantem_string():
    # shift = 0: s[len:] = "" e s[:len] = s
    assert circular_shift(12345, 0) == "12345"


def test_r1_shift_zero_numero_um_digito():
    assert circular_shift(7, 0) == "7"


def test_r1_rotacao_intermediaria_shift_1():
    assert circular_shift(12345, 1) == "51234"


def test_r1_rotacao_intermediaria_shift_2():
    assert circular_shift(12345, 2) == "45123"


def test_r1_rotacao_intermediaria_shift_3():
    assert circular_shift(12345, 3) == "34512"


def test_r1_rotacao_intermediaria_shift_4():
    assert circular_shift(12345, 4) == "23451"


def test_r1_shift_igual_ao_tamanho_retorna_original():
    # shift == len(s): não entra no ramo de reversão (shift > len é falso)
    assert circular_shift(12345, 5) == "12345"


def test_r1_numero_com_zeros_preservados():
    assert circular_shift(1020, 1) == "0102"


def test_r1_numero_com_zeros_shift_2():
    assert circular_shift(1020, 2) == "2010"


def test_r1_numero_negativo_usa_sinal_como_caractere():
    # str(-12) == "-12"; o sinal é tratado como parte da string
    assert circular_shift(-12, 1) == "2-1"


def test_r1_numero_negativo_shift_igual_tamanho():
    assert circular_shift(-12, 3) == "-12"


def test_r1_numero_negativo_shift_zero():
    assert circular_shift(-12, 0) == "-12"


def test_r1_numero_um_digito_shift_1_igual_tamanho():
    # len == 1, shift == 1: não reverte, rotação resulta no mesmo dígito
    assert circular_shift(5, 1) == "5"


# ---------------------------------------------------------------------------
# R2 — Se shift > número de dígitos, retorna os dígitos invertidos
# ---------------------------------------------------------------------------

def test_r2_shift_um_acima_do_tamanho_reverte():
    # len == 2, shift == 3 > 2 → reversão
    assert circular_shift(12, 3) == "21"


def test_r2_shift_muito_maior_que_tamanho_reverte():
    assert circular_shift(12345, 100) == "54321"


def test_r2_shift_limite_inferior_do_ramo_reverte():
    # Limite: shift == len + 1 entra no ramo de reversão
    assert circular_shift(12345, 6) == "54321"


def test_r2_shift_igual_tamanho_nao_reverte():
    # Limite: shift == len NÃO entra no ramo de reversão
    assert circular_shift(12345, 5) == "12345"
    assert circular_shift(12345, 5) != "54321"


def test_r2_reversao_com_zeros():
    assert circular_shift(1020, 10) == "0201"


def test_r2_reversao_numero_negativo():
    # str(-12) == "-12", reverte para "21-"
    assert circular_shift(-12, 10) == "21-"


def test_r2_reversao_numero_um_digito():
    # len == 1, shift == 2 > 1 → reversão de um caractere é o próprio
    assert circular_shift(7, 2) == "7"


def test_r2_reversao_numero_um_digito_shift_grande():
    assert circular_shift(9, 1000) == "9"


def test_r2_shift_negativo_nao_entra_no_ramo_de_reversao():
    # shift < 0 não satisfaz shift > len(s); cai no else com fatiamento
    # len == 2, shift == -1 → s[3:] + s[:3] = "" + "12" = "12"
    assert circular_shift(12, -1) == "12"


def test_r2_shift_negativo_grande_no_else():
    # len == 5, shift == -2 → s[7:] + s[:7] = "" + "12345"
    assert circular_shift(12345, -2) == "12345"


# ---------------------------------------------------------------------------
# Caminhos de tipo / entradas especiais tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_x_zero_shift_zero():
    assert circular_shift(0, 0) == "0"


def test_r2_x_zero_shift_maior_que_tamanho():
    assert circular_shift(0, 5) == "0"


def test_r1_resultado_e_sempre_string():
    assert isinstance(circular_shift(12, 1), str)
    assert isinstance(circular_shift(12, 5), str)


def test_r1_shift_float_com_valor_inteiro_falha_no_fatiamento():
    # Entrada inválida: shift float quebra o fatiamento (TypeError)
    with pytest.raises(TypeError):
        circular_shift(12, 1.0)


def test_r1_shift_none_levanta_erro():
    with pytest.raises(TypeError):
        circular_shift(12, None)


def test_r1_shift_string_levanta_erro():
    # "1" > 2 em Python 3 gera TypeError na comparação
    with pytest.raises(TypeError):
        circular_shift(12, "1")
