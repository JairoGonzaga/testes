import pytest
from alvo import multiply


# R1 — Retorna o produto dos algarismos das unidades (último dígito) de a e b.

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (148, 412, 16),   # 8 * 2
        (19, 28, 72),     # 9 * 8
    ],
)
def test_r1_exemplos_da_docstring_produto_das_unidades(a, b, esperado):
    assert multiply(a, b) == esperado


def test_r1_unidade_zero_resulta_em_zero():
    # 2020 tem unidade 0; 1851 tem unidade 1 -> 0 * 1 = 0
    assert multiply(2020, 1851) == 0


def test_r1_entrada_negativa_usa_o_algarismo_da_unidade():
    # -15 tem unidade 5 (valor absoluto) -> 4 * 5 = 20
    assert multiply(14, -15) == 20


@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (0, 0, 0),        # ambas as unidades são zero
        (5, 5, 25),       # unidades iguais e ímpares
        (9, 9, 81),       # maior algarismo de unidade
        (10, 10, 0),      # unidades zero em números de dois dígitos
        (7, 3, 21),       # números de um dígito
    ],
)
def test_r1_valores_limite_de_unidade(a, b, esperado):
    assert multiply(a, b) == esperado


def test_r1_ignora_dezenas_e_centenas():
    # Apenas as unidades importam: 1234 -> 4, 5678 -> 8 -> 32
    assert multiply(1234, 5678) == 32
    # Mesmo produto de unidades com dezenas diferentes -> mesmo resultado
    assert multiply(101, 2) == multiply(11, 12) == 2


def test_r1_negativos_em_ambos_os_argumentos():
    # -12 -> unidade 2, -34 -> unidade 4 -> 8
    assert multiply(-12, -34) == 8


def test_r1_comutatividade():
    assert multiply(148, 412) == multiply(412, 148)
    assert multiply(14, -15) == multiply(-15, 14)
