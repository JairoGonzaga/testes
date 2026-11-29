import pytest

from alvo import decimal_to_binary


# R1 — Converte decimal para binário e envolve o resultado com "db" no início e no fim.


def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_zero_retorna_db0db():
    # bin(0) == "0b0" -> "0"
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    # menor valor positivo: bin(1) == "0b1"
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_tres_retorna_db11db():
    assert decimal_to_binary(3) == "db11db"


def test_r1_resultado_comeca_e_termina_com_db():
    resultado = decimal_to_binary(42)
    assert resultado.startswith("db")
    assert resultado.endswith("db")


def test_r1_resultado_contem_apenas_0_e_1_entre_os_delimitadores():
    resultado = decimal_to_binary(123)
    miolo = resultado[2:-2]
    assert miolo != ""
    assert set(miolo) <= {"0", "1"}


def test_r1_miolo_corresponde_a_representacao_binaria_padrao():
    for n in [0, 1, 2, 5, 8, 15, 16, 31, 32, 255, 1024]:
        assert decimal_to_binary(n) == "db" + bin(n)[2:] + "db"


# R1 — Valores-limite de potências de dois (bordas de comprimento de bits).


def test_r1_limite_potencia_de_dois_menos_um_7():
    # 7 = 0b111 (3 bits)
    assert decimal_to_binary(7) == "db111db"


def test_r1_limite_potencia_de_dois_8():
    # 8 = 0b1000 (4 bits)
    assert decimal_to_binary(8) == "db1000db"


def test_r1_limite_potencia_de_dois_menos_um_63():
    assert decimal_to_binary(63) == "db111111db"


def test_r1_limite_potencia_de_dois_64():
    assert decimal_to_binary(64) == "db1000000db"


def test_r1_limite_potencia_de_dois_menos_um_1023():
    assert decimal_to_binary(1023) == "db1111111111db"


def test_r1_limite_potencia_de_dois_1024():
    assert decimal_to_binary(1024) == "db10000000000db"


# R1 — Números grandes (inteiros arbitrários do Python).


def test_r1_inteiro_grande_2_elevado_a_100():
    n = 2**100
    assert decimal_to_binary(n) == "db1" + "0" * 100 + "db"


def test_r1_inteiro_grande_mersenne_127():
    n = 2**127 - 1
    assert decimal_to_binary(n) == "db" + "1" * 127 + "db"


# R1 — Entradas inválidas: o código delega a bin(), que levanta TypeError para tipos não inteiros.


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary([15])


def test_r1_sem_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary()


# R1 — Negativos: bin() aceita inteiros negativos e produz o sinal '-' antes do prefixo.
# Como o código faz bin(decimal)[2:], o resultado para negativos é fixado abaixo.


def test_r1_negativo_menos_um_preserva_comportamento_atual():
    # bin(-1) == "-0b1"; [2:] == "b1"; resultado "dbb1db"
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_negativo_menos_quinze_preserva_comportamento_atual():
    # bin(-15) == "-0b1111"; [2:] == "b1111"
    assert decimal_to_binary(-15) == "dbb1111db"


def test_r1_booleanos_seguem_comportamento_de_inteiro():
    # bool é subclasse de int: bin(True) == "0b1"
    assert decimal_to_binary(True) == "db1db"
    assert decimal_to_binary(False) == "db0db"
