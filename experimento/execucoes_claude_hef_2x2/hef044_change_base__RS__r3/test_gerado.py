import pytest

from alvo import change_base


# R1 — Conversão de base da representação de x para a base informada.
# Exemplos da docstring


def test_r1_docstring_exemplo_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_docstring_exemplo_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_docstring_exemplo_7_base_2():
    assert change_base(7, 2) == "111"


# R1 — Caminho do laço: x > 0 executa ao menos uma vez


def test_r1_x_um_uma_iteracao():
    assert change_base(1, 2) == "1"


def test_r1_x_um_base_3():
    assert change_base(1, 3) == "1"


def test_r1_x_base_igual_x_gera_dois_digitos():
    # 5 em base 5 == "10"
    assert change_base(5, 5) == "10"


def test_r1_x_menor_que_base_um_digito():
    # 2 < 3 -> um único dígito
    assert change_base(2, 3) == "2"


def test_r1_x_igual_base_menos_um_um_digito():
    # 2 em base 3 é o maior valor de um dígito
    assert change_base(2, 3) == "2"
    assert change_base(9, 10) == "9"


def test_r1_x_igual_base_gera_10():
    assert change_base(10, 10) == "10"
    assert change_base(3, 3) == "10"


def test_r1_x_base_potencia_zeros():
    assert change_base(16, 2) == "10000"
    assert change_base(9, 3) == "100"


def test_r1_base_dois_multiplos_de_potencias():
    assert change_base(4, 2) == "100"
    assert change_base(15, 2) == "1111"


def test_r1_base_dez_identidade():
    assert change_base(0, 10) == ""
    assert change_base(123, 10) == "123"


def test_r1_base_nove():
    assert change_base(80, 9) == "88"


def test_r1_grandes_valores():
    assert change_base(1024, 2) == "10000000000"
    assert change_base(255, 16) == "ff"


# R1 — Caminho do laço: x == 0 não entra no laço e retorna string vazia


def test_r1_x_zero_retorna_string_vazia():
    assert change_base(0, 2) == ""


def test_r1_x_zero_outras_bases():
    assert change_base(0, 3) == ""
    assert change_base(0, 10) == ""


# R1 — Entradas inválidas: x negativo não entra no laço (retorna "")


def test_r1_x_negativo_retorna_string_vazia():
    assert change_base(-1, 2) == ""


def test_r1_x_negativo_grande_retorna_string_vazia():
    assert change_base(-100, 3) == ""


# R1 — Entradas inválidas: base 0 e base 1


def test_r1_base_zero_x_positivo_levanta_zero_division():
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_um_x_positivo_levanta_laco_infinito_nao_testado():
    # Com base 1, x % 1 == 0 e x //= 1 mantém x: o laço nunca termina.
    # Não há teste executável para esse caminho; ver comentário acima.
    pass


def test_r1_base_zero_x_zero_nao_levanta():
    # x == 0 não entra no laço, então base 0 não é usada
    assert change_base(0, 0) == ""


def test_r1_base_negativa_x_zero_nao_levanta():
    assert change_base(0, -2) == ""


# R1 — Base negativa com x positivo: o módulo do Python produz dígitos negativos


def test_r1_base_negativa_x_positivo_comportamento_atual():
    # 5 % -2 == -1 ; 5 // -2 == -3 ; -3 % -2 == -1 ; -3 // -2 == 1 ;
    # 1 % -2 == -1 ; 1 // -2 == -1 ; -1 % -2 == -1 ; -1 // -2 == 0
    assert change_base(5, -2) == "-1-1-1-1"


def test_r1_base_negativa_x_um():
    assert change_base(1, -2) == "-1"


# R1 — Tipos: valores não inteiros não são suportados pela regra


def test_r1_x_float_levanta_type_error():
    with pytest.raises(TypeError):
        change_base(8.0, 2)


def test_r1_base_none_levanta_type_error():
    with pytest.raises(TypeError):
        change_base(8, None)
