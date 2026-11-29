import pytest
from alvo import decimal_to_binary


# R1 — Conversão de decimal para binário com prefixo e sufixo "db"

def test_r1_exemplo_15_retorna_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_exemplo_32_retorna_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_resultado_e_string():
    assert isinstance(decimal_to_binary(7), str)


def test_r1_resultado_comeca_e_termina_com_db():
    resultado = decimal_to_binary(10)
    assert resultado.startswith("db")
    assert resultado.endswith("db")


def test_r1_caracteres_do_miolo_sao_apenas_0_e_1():
    resultado = decimal_to_binary(123)
    miolo = resultado[2:-2]
    assert miolo != ""
    assert set(miolo) <= {"0", "1"}


def test_r1_zero_retorna_db0db():
    assert decimal_to_binary(0) == "db0db"


def test_r1_um_retorna_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_dois_retorna_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_potencia_de_dois_limite_1024():
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_valor_grande_255():
    assert decimal_to_binary(255) == "db11111111db"
