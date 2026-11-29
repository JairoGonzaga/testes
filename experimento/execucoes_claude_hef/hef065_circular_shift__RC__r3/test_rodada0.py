import pytest
from alvo import circular_shift


# R1 — Deslocamento circular dos dígitos para a direita; se shift > número de dígitos, inverte.

# Exemplos da docstring
def test_r1_docstring_exemplo_shift_1():
    assert circular_shift(12, 1) == "21"


def test_r1_docstring_exemplo_shift_2_igual_ao_numero_de_digitos():
    assert circular_shift(12, 2) == "12"


# Caminho if (shift > len(s)) -> retorna s[::-1]
def test_r1_shift_maior_que_numero_de_digitos_inverte():
    assert circular_shift(12, 3) == "21"


def test_r1_shift_maior_que_numero_de_digitos_inverte_numero_maior():
    assert circular_shift(12345, 6) == "54321"


def test_r1_shift_muito_maior_que_numero_de_digitos_inverte():
    assert circular_shift(123, 100) == "321"


# Limite: shift == len(s) -> caminho else, desloca tudo (resultado igual ao original)
def test_r1_limite_shift_igual_ao_numero_de_digitos_else():
    assert circular_shift(123, 3) == "123"


# Limite: shift == len(s) + 1 -> caminho if (inversão)
def test_r1_limite_shift_um_acima_do_numero_de_digitos_inverte():
    assert circular_shift(123, 4) == "321"


# Limite: shift == len(s) - 1 -> caminho else


# Limite: shift == 0 -> caminho else com s[len(s):] + s[:len(s)] == s
def test_r1_limite_shift_zero_mantem_original():
    assert circular_shift(123, 0) == "123"


# Shift = 1 com mais dígitos
def test_r1_shift_1_rotaciona_um_digito():
    assert circular_shift(12345, 1) == "51234"


def test_r1_shift_2_rotaciona_dois_digitos():
    assert circular_shift(12345, 2) == "45123"


def test_r1_shift_3_rotaciona_tres_digitos():
    assert circular_shift(12345, 3) == "34512"


# Número de um único dígito
def test_r1_numero_um_digito_shift_zero():
    assert circular_shift(7, 0) == "7"


def test_r1_numero_um_digito_shift_igual_a_um():
    assert circular_shift(7, 1) == "7"


def test_r1_numero_um_digito_shift_maior_que_um_inverte():
    assert circular_shift(7, 2) == "7"


# Zero como entrada
def test_r1_entrada_zero_shift_zero():
    assert circular_shift(0, 0) == "0"


def test_r1_entrada_zero_shift_maior_que_um_inverte():
    assert circular_shift(0, 5) == "0"


# Números com zeros internos e à direita (str preserva zeros)
def test_r1_preserva_zeros_a_esquerda_apos_deslocamento():
    assert circular_shift(1020, 1) == "0102"


def test_r1_inversao_com_zeros():
    assert circular_shift(100, 4) == "001"


# Números negativos: str(-12) inclui o sinal como caractere
def test_r1_negativo_shift_zero_mantem_sinal_na_string():
    assert circular_shift(-12, 0) == "-12"


def test_r1_negativo_shift_1_desloca_incluindo_sinal():
    assert circular_shift(-12, 1) == "2-1"




# Shift negativo: len(s) - shift > len(s), fatia s[len(s)-shift:] fica vazia
def test_r1_shift_negativo_comportamento_atual():
    assert circular_shift(12, -1) == "12"


def test_r1_shift_negativo_grande_comportamento_atual():
    assert circular_shift(123, -2) == "123"


# Tipos de entrada não inteiros que o código aceita via str()
def test_r1_entrada_string_numerica_funciona_via_str():
    assert circular_shift("12", 1) == "21"


def test_r1_shift_float_inteiro_lanca_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, 1.0)


def test_r1_shift_none_lanca_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, None)


def test_r1_shift_string_lanca_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, "1")


def test_r1_entrada_none_converte_para_string_none():
    assert circular_shift(None, 0) == "None"


def test_r1_entrada_none_shift_maior_que_comprimento_inverte():
    assert circular_shift(None, 10) == "enoN"
