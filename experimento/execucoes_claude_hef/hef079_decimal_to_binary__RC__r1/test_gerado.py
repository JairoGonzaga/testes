import pytest

from alvo import decimal_to_binary


# R1: a função devolve "db" + representação binária + "db"


def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_resultado_comeca_com_db():
    assert decimal_to_binary(5).startswith("db")


def test_r1_resultado_termina_com_db():
    assert decimal_to_binary(5).endswith("db")


def test_r1_resultado_tem_comprimento_binario_mais_quatro():
    # bin(5) = '0b101' -> '101' tem 3 caracteres; total = 3 + 4 = 7
    assert len(decimal_to_binary(5)) == 7


def test_r1_conteudo_entre_db_contem_apenas_0_e_1():
    resultado = decimal_to_binary(123)
    miolo = resultado[2:-2]
    assert set(miolo) <= {"0", "1"}


# R1: valores-limite e casos de borda


def test_r1_zero_retorna_db0db():
    # bin(0) = '0b0' -> '0'
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_tres_retorna_db11db():
    assert decimal_to_binary(3) == "db11db"


def test_r1_potencia_de_dois_limite_inferior_128():
    # 127 = 1111111 (7 bits), 128 = 10000000 (8 bits): fronteira de comprimento
    assert decimal_to_binary(127) == "db1111111db"
    assert decimal_to_binary(128) == "db10000000db"


def test_r1_potencia_de_dois_256():
    assert decimal_to_binary(256) == "db100000000db"


def test_r1_um_abaixo_de_potencia_de_dois_todos_uns():
    assert decimal_to_binary(255) == "db11111111db"


def test_r1_valor_grande():
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_valor_grande_com_todos_uns():
    assert decimal_to_binary(1023) == "db1111111111db"


# R1: entradas inválidas / tipos não inteiros
# O código atual delega a bin(), que rejeita floats e strings com TypeError.


def test_r1_float_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.0)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


# R1: negativos — bin() usa sinal explícito, o código preserva esse formato


def test_r1_negativo_menos_um_preserva_sinal():
    # bin(-1) = '-0b1' -> [2:] = 'b1' ; resultado atual = 'dbb1db'
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_negativo_menos_cinco_preserva_formato_do_codigo_atual():
    # bin(-5) = '-0b101' -> [2:] = 'b101'
    assert decimal_to_binary(-5) == "dbb101db"


def test_r1_negativo_zero_inteiro_equivale_a_zero():
    # -0 é 0 em inteiros
    assert decimal_to_binary(-0) == "db0db"
