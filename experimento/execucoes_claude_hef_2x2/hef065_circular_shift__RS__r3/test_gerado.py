import pytest
from alvo import circular_shift


# R1: deslocamento circular dos dígitos para a direita, retorno em string.
# Exemplos da docstring.

def test_r1_docstring_exemplo_shift_1():
    assert circular_shift(12, 1) == "21"


def test_r1_docstring_exemplo_shift_2_igual_ao_numero_de_digitos():
    assert circular_shift(12, 2) == "12"


# R1: caminho do "else" com shift == 0 (fatia len(s)-0 = len(s) -> vazio + s).

def test_r1_shift_zero_mantem_digitos():
    assert circular_shift(12345, 0) == "12345"


# R1: shift menor que o número de dígitos (rotação parcial).

def test_r1_shift_1_rotaciona_ultimo_digito_para_frente():
    assert circular_shift(12345, 1) == "51234"


def test_r1_shift_2_rotaciona_dois_digitos():
    assert circular_shift(12345, 2) == "45123"


def test_r1_shift_len_menos_1_rotacao_quase_completa():
    assert circular_shift(12345, 4) == "23451"


# R1 (limite): shift == len(s) cai no "else" (não é > len).
# Fatia len(s)-len(s) = 0 -> '' + s = s (sem alteração).

def test_r1_shift_igual_ao_numero_de_digitos_nao_altera():
    assert circular_shift(12345, 5) == "12345"


# R1 (limite): shift == len(s) + 1 cai no "if" -> inverte os dígitos.

def test_r1_shift_uma_unidade_acima_do_numero_de_digitos_inverte():
    assert circular_shift(12345, 6) == "54321"


# R1: shift muito maior que o número de dígitos -> inverte.

def test_r1_shift_muito_maior_inverte_digitos():
    assert circular_shift(12345, 100) == "54321"


# R1: número de um único dígito.

def test_r1_um_digito_shift_0_mantem():
    assert circular_shift(7, 0) == "7"


def test_r1_um_digito_shift_1_igual_ao_tamanho_mantem():
    assert circular_shift(7, 1) == "7"


def test_r1_um_digito_shift_2_maior_que_tamanho_inverte_resulta_igual():
    assert circular_shift(7, 2) == "7"


# R1: número com zeros internos e à direita (conversão para str preserva zeros).

def test_r1_preserva_zeros_a_direita():
    assert circular_shift(100, 1) == "010"


def test_r1_preserva_zeros_com_shift_2():
    assert circular_shift(100, 2) == "001"


def test_r1_inversao_com_zeros():
    assert circular_shift(100, 4) == "001"


# R1: zero como entrada.

def test_r1_x_zero_shift_0():
    assert circular_shift(0, 0) == "0"


def test_r1_x_zero_shift_1():
    assert circular_shift(0, 1) == "0"


# R1: inteiros negativos. str(-12) == "-12", o sinal é tratado como caractere.

def test_r1_negativo_shift_1_trata_sinal_como_caractere():
    assert circular_shift(-12, 1) == "2-1"


def test_r1_negativo_shift_2_igual_ao_tamanho_da_string():
    assert circular_shift(-12, 2) == "-12"


def test_r1_negativo_shift_3_inverte_string_incluindo_sinal():
    assert circular_shift(-12, 3) == "21-"


# R1: shift negativo. len(s) - shift > len(s), fatia vazia; o resultado
# é s[len(s)-shift:] (vazio) + s[:len(s)-shift] (s inteiro) = s.

def test_r1_shift_negativo_retorna_string_original():
    assert circular_shift(12345, -1) == "12345"


def test_r1_shift_negativo_grande_retorna_string_original():
    assert circular_shift(12, -5) == "12"


# R1: tipos de entrada. A função usa str(x), então aceita objetos
# cujo __str__ produza dígitos; testa comportamento atual com bool/float.

def test_r1_bool_true_shift_0_usa_str_do_bool():
    assert circular_shift(True, 0) == "True"


def test_r1_float_usa_representacao_str_do_float():
    assert circular_shift(1.5, 1) == "5.1"


# R1: entradas inválidas do tipo shift levantam TypeError
# (comparação entre str e int em Python 3).

def test_r1_shift_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, "1")


def test_r1_shift_none_levanta_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, None)


# R1: x é None -> str(None) == "None", e o deslocamento opera sobre essa string.

def test_r1_x_none_shift_0_usa_str_none():
    assert circular_shift(None, 0) == "None"


def test_r1_x_none_shift_1():
    assert circular_shift(None, 1) == "eNon"


# R1: ponto de parada de rotação: len(s) - shift == 1 (shift == len(s) - 1).

def test_r1_shift_len_menos_1_para_dois_digitos():
    assert circular_shift(12, 1) == "21"


# R1: número grande com muitos dígitos.

def test_r1_numero_grande_shift_parcial():
    assert circular_shift(1234567890, 3) == "8901234567"


def test_r1_numero_grande_shift_maior_inverte():
    assert circular_shift(1234567890, 11) == "0987654321"
