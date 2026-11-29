import pytest

from alvo import decimal_to_binary


# R1 — Conversão de decimal para binário com prefixo e sufixo "db"

@pytest.mark.parametrize(
    "entrada, esperado",
    [
        (15, "db1111db"),   # exemplo da docstring
        (32, "db100000db"), # exemplo da docstring
    ],
)
def test_r1_exemplos_da_docstring(entrada, esperado):
    assert decimal_to_binary(entrada) == esperado


@pytest.mark.parametrize(
    "entrada, binario",
    [
        (0, "0"),
        (1, "1"),
        (2, "10"),
        (3, "11"),
        (7, "111"),
        (8, "1000"),
        (10, "1010"),
        (255, "11111111"),
        (1024, "10000000000"),
    ],
)
def test_r1_conversao_binaria_correta(entrada, binario):
    assert decimal_to_binary(entrada) == f"db{binario}db"


def test_r1_retorna_string():
    assert isinstance(decimal_to_binary(5), str)


def test_r1_prefixo_e_sufixo_db_presentes():
    resultado = decimal_to_binary(9)
    assert resultado.startswith("db")
    assert resultado.endswith("db")


def test_r1_apenas_zeros_e_uns_no_miolo():
    resultado = decimal_to_binary(123)
    miolo = resultado[2:-2]
    assert miolo != ""
    assert set(miolo) <= {"0", "1"}


def test_r1_zero_retorna_db0db():
    # Valor-limite inferior do domínio não negativo
    assert decimal_to_binary(0) == "db0db"
