import pytest
from alvo import circular_shift


# ---------------------------------------------------------------------------
# R1 — Rotação circular dos dígitos (shift <= número de dígitos)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_shift_1():
    # Exemplo da docstring: circular_shift(12, 1) -> "21"
    assert circular_shift(12, 1) == "21"


def test_r1_exemplo_docstring_shift_2_igual_ao_tamanho():
    # Exemplo da docstring: circular_shift(12, 2) -> "12"
    assert circular_shift(12, 2) == "12"


def test_r1_shift_zero_mantem_string_original():
    # shift == 0: s[len(s):] + s[:len(s)] == s
    assert circular_shift(12345, 0) == "12345"


def test_r1_shift_1_em_inteiro_com_tres_digitos():
    assert circular_shift(123, 1) == "312"


def test_r1_shift_2_em_inteiro_com_tres_digitos():
    assert circular_shift(123, 2) == "231"


def test_r1_shift_3_igual_ao_tamanho_retorna_original():
    # shift == len(s): não entra no ramo de reversão (condição é '>')
    assert circular_shift(123, 3) == "123"


def test_r1_shift_1_em_inteiro_de_um_digito():
    # shift == len(s): rotação completa, resultado igual ao original
    assert circular_shift(7, 1) == "7"


def test_r1_shift_0_em_inteiro_de_um_digito():
    assert circular_shift(7, 0) == "7"


def test_r1_shift_1_em_inteiro_grande():
    assert circular_shift(987654321, 1) == "198765432"


def test_r1_shift_4_em_inteiro_de_cinco_digitos():
    assert circular_shift(12345, 4) == "23451"


def test_r1_inteiro_negativo_inclui_sinal_na_string():
    # str(-12) == "-12"; a rotação opera sobre os caracteres da string,
    # incluindo o '-'.
    assert circular_shift(-12, 1) == "2-1"


def test_r1_inteiro_negativo_shift_zero():
    assert circular_shift(-12, 0) == "-12"


def test_r1_zero_como_entrada():
    assert circular_shift(0, 0) == "0"


def test_r1_zero_como_entrada_shift_1_maior_que_tamanho_retorna_reverso():
    # str(0) == "0", len == 1, shift 1 não é > 1 -> rotação; resultado "0"
    assert circular_shift(0, 1) == "0"


# ---------------------------------------------------------------------------
# R2 — Se shift > número de dígitos, retorna os dígitos invertidos
# ---------------------------------------------------------------------------

def test_r2_shift_um_acima_do_tamanho_reverte():
    # len("12") == 2, shift == 3 > 2 -> reverso
    assert circular_shift(12, 3) == "21"


def test_r2_shift_bem_acima_do_tamanho_reverte():
    assert circular_shift(12345, 100) == "54321"


def test_r2_limite_inferior_shift_igual_tamanho_nao_reverte():
    # shift == len(s): ramo 'else' (não reverte). Para 12 -> "12"
    assert circular_shift(12, 2) == "12"


def test_r2_limite_superior_shift_um_acima_reverte_em_inteiro_de_um_digito():
    # len("5") == 1, shift == 2 > 1 -> reverso de "5" = "5"
    assert circular_shift(5, 2) == "5"


def test_r2_shift_grande_em_inteiro_de_um_digito_retorna_mesmo_digito():
    assert circular_shift(9, 10) == "9"


def test_r2_reversao_com_negativo_inverte_sinal_para_o_fim():
    # str(-123) == "-123", len == 4, shift 5 > 4 -> reverso "321-"
    assert circular_shift(-123, 5) == "321-"


def test_r2_reversao_preserva_zeros_a_esquerda_como_caracteres():
    # str(100) == "100", shift 4 > 3 -> reverso "001"
    assert circular_shift(100, 4) == "001"


def test_r2_reversao_em_inteiro_com_muitos_digitos():
    assert circular_shift(1234567890, 11) == "0987654321"


# ---------------------------------------------------------------------------
# Caminhos e valores-limite adicionais (cobertura de ramos / comparações)
# ---------------------------------------------------------------------------

def test_r1_ramo_else_rotacao_com_shift_menor_que_tamanho():
    # Caminho 'else' com shift < len(s)
    assert circular_shift(4567, 1) == "7456"


def test_r1_ramo_else_rotacao_com_shift_igual_zero_em_tamanho_grande():
    assert circular_shift(4567, 0) == "4567"


def test_r2_ramo_if_com_shift_exatamente_len_mais_um_em_tamanho_grande():
    # len("4567") == 4, shift == 5 > 4 -> reverso
    assert circular_shift(4567, 5) == "7654"


def test_r1_resultado_sempre_string():
    assert isinstance(circular_shift(12, 1), str)
    assert isinstance(circular_shift(12, 5), str)


def test_r1_preserva_comprimento_na_rotacao():
    resultado = circular_shift(123456, 2)
    assert len(resultado) == len("123456")


def test_r2_preserva_comprimento_na_reversao():
    resultado = circular_shift(123, 10)
    assert len(resultado) == len("123")


def test_r1_shift_com_valor_negativo_segue_fatiamento_python():
    # shift negativo não é tratado explicitamente pelo código atual:
    # len(s) - (-1) = len(s) + 1 > len(s) -> fatiamento produz "" + s[:len+1]
    # Fixa o comportamento atual: s[len+1:] é "" e s[:len+1] é s -> s.
    assert circular_shift(123, -1) == "123"


def test_r1_shift_com_valor_negativo_menor_resulta_no_mesmo_texto():
    assert circular_shift(12, -5) == "12"
