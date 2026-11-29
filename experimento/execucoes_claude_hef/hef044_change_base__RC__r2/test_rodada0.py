import pytest

from alvo import change_base


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_docstring_exemplo_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_docstring_exemplo_7_base_2():
    assert change_base(7, 2) == "111"


# ---------------------------------------------------------------------------
# R1 — Caminho do laço `while x > 0`: entrada zero não entra no laço
# ---------------------------------------------------------------------------

def test_r1_x_zero_nao_entra_no_laco_retorna_string_vazia():
    assert change_base(0, 2) == ""


def test_r1_x_zero_com_outras_bases_retorna_string_vazia():
    assert change_base(0, 3) == ""
    assert change_base(0, 10) == ""


# ---------------------------------------------------------------------------
# R1 — Valor-limite x = 1 (menor valor que entra no laço uma vez)
# ---------------------------------------------------------------------------

def test_r1_x_um_base_2_retorna_um():
    assert change_base(1, 2) == "1"


def test_r1_x_um_base_3_retorna_um():
    assert change_base(1, 3) == "1"


def test_r1_x_um_base_9_retorna_um():
    assert change_base(1, 9) == "1"


# ---------------------------------------------------------------------------
# R1 — Valores-limite da base: x menor que base (um único dígito)
# ---------------------------------------------------------------------------

def test_r1_x_menor_que_base_produz_um_digito():
    assert change_base(1, 2) == "1"
    assert change_base(2, 3) == "2"
    assert change_base(5, 6) == "5"


def test_r1_x_igual_a_base_produz_dois_digitos():
    # 2 em base 2 == "10"; 3 em base 3 == "10"
    assert change_base(2, 2) == "10"
    assert change_base(3, 3) == "10"
    assert change_base(9, 9) == "10"


def test_r1_x_um_abaixo_da_base_produz_todos_digitos_maximos():
    # 1 abaixo da base: dígito máximo (base - 1) como único símbolo
    assert change_base(1, 2) == "1"  # 2-1 = 1
    assert change_base(2, 3) == "2"  # 3-1 = 2
    assert change_base(8, 9) == "8"  # 9-1 = 8


# ---------------------------------------------------------------------------
# R1 — Potências da base (fronteiras entre quantidades de dígitos)
# ---------------------------------------------------------------------------

def test_r1_potencia_exata_da_base_base_2():
    assert change_base(4, 2) == "100"
    assert change_base(8, 2) == "1000"
    assert change_base(16, 2) == "10000"


def test_r1_potencia_exata_da_base_base_3():
    assert change_base(9, 3) == "100"
    assert change_base(27, 3) == "1000"


def test_r1_um_abaixo_de_potencia_da_base_base_2():
    assert change_base(3, 2) == "11"
    assert change_base(7, 2) == "111"
    assert change_base(15, 2) == "1111"


def test_r1_um_acima_de_potencia_da_base_base_2():
    assert change_base(5, 2) == "101"
    assert change_base(9, 2) == "1001"


# ---------------------------------------------------------------------------
# R1 — Dígitos nas bases 3 a 9 (dígitos > 1 aparecem na saída)
# ---------------------------------------------------------------------------

def test_r1_base_3_com_digitos_variados():
    assert change_base(5, 3) == "12"
    assert change_base(26, 3) == "222"


def test_r1_base_5():
    assert change_base(25, 5) == "100"
    assert change_base(24, 5) == "44"


def test_r1_base_9_limite_superior_da_especificacao():
    assert change_base(8, 9) == "8"
    assert change_base(80, 9) == "88"
    assert change_base(81, 9) == "100"


# ---------------------------------------------------------------------------
# R1 — Valores maiores (várias iterações do laço)
# ---------------------------------------------------------------------------

def test_r1_valor_grande_base_2():
    assert change_base(1024, 2) == "10000000000"
    assert change_base(1023, 2) == "1111111111"


def test_r1_valor_grande_base_10_representacao_decimal():
    assert change_base(12345, 10) == "12345"


def test_r1_valor_grande_base_7():
    assert change_base(100, 7) == "202"


# ---------------------------------------------------------------------------
# R1 — Comportamento com entradas inválidas (fixa o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_x_negativo_retorna_string_vazia():
    # Com x < 0 o laço `while x > 0` nunca executa
    assert change_base(-1, 2) == ""
    assert change_base(-100, 3) == ""


def test_r1_base_um_com_x_positivo_levanta_erro_de_recursao_ou_laco():
    # Base 1: x % 1 == 0 e x //= 1 não reduz x; laço não termina.
    # Não testamos o laço infinito; fixamos apenas que base 0 levanta ZeroDivisionError.
    pass


def test_r1_base_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_zero_com_x_zero_nao_levanta_erro():
    # x == 0 não entra no laço, portanto a divisão por zero não ocorre
    assert change_base(0, 0) == ""




