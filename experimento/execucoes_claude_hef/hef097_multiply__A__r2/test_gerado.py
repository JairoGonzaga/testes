import pytest
from alvo import multiply


# R1 — Retorna o produto dos algarismos das unidades dos dois inteiros.

def test_r1_exemplo_148_412_retorna_16():
    # unidades: 8 * 2 = 16
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    # unidades: 9 * 8 = 72
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    # unidades: 0 * 1 = 0
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_negativo_15_retorna_20():
    # unidades: 4 * 5 = 20 (o sinal do segundo operando não altera o resultado)
    assert multiply(14, -15) == 20


def test_r1_ambos_zero_retorna_0():
    # unidades: 0 * 0 = 0 (valor-limite)
    assert multiply(0, 0) == 0


def test_r1_um_operando_zero_retorna_0():
    # unidades: 0 * 7 = 0 (valor-limite)
    assert multiply(10, 7) == 0


def test_r1_algarismo_9_com_9_retorna_81():
    # unidades: 9 * 9 = 81 (valor-limite do maior algarismo)
    assert multiply(9, 9) == 81


def test_r1_numeros_de_um_digito_retornam_produto_direto():
    # unidades: 3 * 4 = 12
    assert multiply(3, 4) == 12


def test_r1_ambos_negativos_usa_algarismo_das_unidades():
    # unidades: 4 * 5 = 20 (ambos negativos, apenas unidades importam)
    assert multiply(-14, -15) == 20


def test_r1_apenas_unidades_importam_nao_dezenas():
    # unidades: 1 * 1 = 1, dezenas (5 e 9) não influenciam
    assert multiply(51, 91) == 1


@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (148, 412, 16),
        (19, 28, 72),
        (2020, 1851, 0),
        (14, -15, 20),
        (0, 0, 0),
        (9, 9, 81),
    ],
)
def test_r1_parametrizado_com_exemplos_da_docstring_e_limites(a, b, esperado):
    assert multiply(a, b) == esperado
