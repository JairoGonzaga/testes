import pytest
from alvo import decimal_to_binary


# R1 — Formato: prefixo "db", representação binária de `decimal`, sufixo "db".

def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_retorno_e_string():
    assert isinstance(decimal_to_binary(5), str)


def test_r1_string_comeca_com_db():
    assert decimal_to_binary(10).startswith("db")


def test_r1_string_termina_com_db():
    assert decimal_to_binary(10).endswith("db")


def test_r1_conteudo_entre_prefixo_e_sufixo_contem_apenas_0_e_1():
    resultado = decimal_to_binary(37)
    miolo = resultado[2:-2]
    assert miolo != ""
    assert set(miolo) <= {"0", "1"}


def test_r1_comprimento_total_e_miolo_mais_quatro():
    # bin(5) == '0b101' -> miolo '101' (3 chars) + 4 chars de 'db'
    assert len(decimal_to_binary(5)) == 3 + 4


# R1 — Valores-limite do zero e de potências de dois.

def test_r1_zero_retorna_db0db():
    # bin(0) == '0b0' -> o código devolve o miolo "0"
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_potencia_de_dois_1024():
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_um_menos_que_potencia_de_dois_255():
    assert decimal_to_binary(255) == "db11111111db"


def test_r1_um_acima_de_potencia_de_dois_257():
    assert decimal_to_binary(257) == "db100000001db"


def test_r1_numero_grande():
    assert decimal_to_binary(123456789) == "db111010110111100110100010101db"


# R1 — Entradas negativas: o código usa bin(), que devolve '-' + binário.

def test_r1_negativo_menos_um():
    # bin(-1) == '-0b1' -> [2:] == 'b1' -> comportamento atual preservado
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_negativo_menos_quinze():
    # bin(-15) == '-0b1111' -> [2:] == 'b1111'
    assert decimal_to_binary(-15) == "dbb1111db"


# R1 — Entradas inválidas: o código não valida tipo; bin() levanta TypeError.

def test_r1_entrada_float_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_sem_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        decimal_to_binary()
