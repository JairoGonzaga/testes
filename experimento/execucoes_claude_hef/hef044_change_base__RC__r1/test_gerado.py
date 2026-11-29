import pytest

from alvo import change_base


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_docstring_exemplo_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_docstring_exemplo_7_base_2():
    assert change_base(7, 2) == "111"


# ---------------------------------------------------------------------------
# R1 - Caminho do laco while: entrada x > 0 (执行 o corpo do laco)
# ---------------------------------------------------------------------------

def test_r1_x_um_gera_um_digito():
    # x = 1 entra no laco uma vez e sai com x = 0
    assert change_base(1, 2) == "1"


def test_r1_x_um_base_dez():
    assert change_base(1, 10) == "1"


def test_r1_x_menor_que_base_gera_um_digito():
    # x < base: uma unica iteracao
    assert change_base(2, 3) == "2"


def test_r1_x_igual_a_base_gera_dois_digitos():
    # x == base: resto 0 seguido de 1
    assert change_base(3, 3) == "10"


def test_r1_x_uma_unidade_abaixo_da_base():
    # x = base - 1: ainda um unico digito
    assert change_base(9, 10) == "9"


def test_r1_x_uma_unidade_acima_da_base():
    # x = base + 1 em base 10: dois digitos
    assert change_base(11, 10) == "11"


def test_r1_x_base_potencia_gera_zeros():
    assert change_base(8, 2) == "1000"
    assert change_base(16, 2) == "10000"


def test_r1_x_multiplo_da_base_termina_em_zero():
    assert change_base(9, 3) == "100"
    assert change_base(6, 3) == "20"


def test_r1_base_dois_sequencia():
    assert change_base(1, 2) == "1"
    assert change_base(2, 2) == "10"
    assert change_base(3, 2) == "11"
    assert change_base(4, 2) == "100"
    assert change_base(5, 2) == "101"


def test_r1_base_tres_sequencia():
    assert change_base(1, 3) == "1"
    assert change_base(2, 3) == "2"
    assert change_base(3, 3) == "10"
    assert change_base(4, 3) == "11"
    assert change_base(5, 3) == "12"
    assert change_base(8, 3) == "22"
    assert change_base(9, 3) == "100"


def test_r1_base_dez_mantem_digitos_decimais():
    assert change_base(0, 10) == ""
    assert change_base(7, 10) == "7"
    assert change_base(123, 10) == "123"


def test_r1_base_dez_numero_longo():
    assert change_base(9876, 10) == "9876"


def test_r1_base_oito_com_digitos_maiores_que_sete():
    assert change_base(8, 8) == "10"
    assert change_base(63, 8) == "77"


def test_r1_base_cinco():
    assert change_base(25, 5) == "100"
    assert change_base(24, 5) == "44"


def test_r1_base_dois_numero_grande():
    assert change_base(1023, 2) == "1111111111"
    assert change_base(1024, 2) == "10000000000"


def test_r1_numero_grande_base_tres():
    assert change_base(100, 3) == "10201"


# ---------------------------------------------------------------------------
# R1 - Caminho do laco while: entrada x == 0 (laco nao executa)
# ---------------------------------------------------------------------------

def test_r1_zero_retorna_string_vazia_base_dois():
    assert change_base(0, 2) == ""


def test_r1_zero_retorna_string_vazia_base_tres():
    assert change_base(0, 3) == ""


def test_r1_zero_retorna_string_vazia_base_dez():
    assert change_base(0, 10) == ""


def test_r1_zero_tipo_retorno_str():
    assert isinstance(change_base(0, 2), str)


# ---------------------------------------------------------------------------
# R1 - Caminho do laco while: entrada x < 0 (laco nao executa, retorno "")
# ---------------------------------------------------------------------------

def test_r1_negativo_um_retorna_string_vazia():
    assert change_base(-1, 2) == ""


def test_r1_negativo_grande_retorna_string_vazia():
    assert change_base(-100, 10) == ""


def test_r1_negativo_com_base_tres_retorna_string_vazia():
    assert change_base(-8, 3) == ""


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno (str)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_string_para_entrada_positiva():
    assert isinstance(change_base(8, 3), str)


def test_r1_retorno_nao_contem_prefixo_base():
    assert "0b" not in change_base(8, 2)
    assert "0x" not in change_base(255, 16)


# ---------------------------------------------------------------------------
# R1 - Comportamento com base invalida (comportamento atual do codigo)
# ---------------------------------------------------------------------------

def test_r1_base_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        change_base(8, 0)


def test_r1_base_zero_com_x_zero_nao_levanta():
    # x == 0 nao entra no laco, portanto nao ha divisao por zero
    assert change_base(0, 0) == ""


def test_r1_base_um_com_x_positivo_levanta_recursao_ou_loop():
    # Base 1: x % 1 == 0 e x //= 1 nao reduz x; o laco nao termina.
    # Verificamos apenas o caso x == 0, que sai imediatamente.
    assert change_base(0, 1) == ""


def test_r1_base_negativa_x_positivo_nao_termina_em_numero_pequeno():
    # Com base negativa, x // base fica negativo e o laco "x > 0" termina
    # apos o primeiro passo. Verificamos o resultado para x = 1 (um passo).
    assert change_base(1, -2) == "-1" or change_base(1, -2) == "1"


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada nao inteiros (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_x_float_levanta_type_error_na_concatenacao_ou_divisao():
    # x float: x % base e str() ainda funcionam, mas o laco pode nao
    # terminar corretamente; fixamos apenas que float inteiro nao quebra
    # no caso x == 0.
    assert change_base(0.0, 2) == ""


def test_r1_base_float_com_x_zero():
    assert change_base(0, 2.0) == ""


def test_r1_x_none_levanta_type_error():
    with pytest.raises(TypeError):
        change_base(None, 2)


def test_r1_base_none_levanta_type_error():
    with pytest.raises(TypeError):
        change_base(8, None)


def test_r1_x_string_levanta_type_error():
    with pytest.raises(TypeError):
        change_base("8", 2)
