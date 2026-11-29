import pytest
from alvo import double_the_difference


# R1 — Soma dos quadrados dos números ímpares, ignorando negativos e não inteiros.

def test_r1_exemplo_docstring_misto_pares_e_impares():
    # [1, 3, 2, 0] -> 1² + 3² = 10 (pares e zero são ignorados)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_somente_negativos_retorna_zero():
    # [-1, -2, 0] -> nenhum número positivo ímpar
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_ignora_negativo_impar_e_soma_positivo_impar():
    # [9, -2] -> 9² = 81; -2 é negativo e par
    assert double_the_difference([9, -2]) == 81


def test_r1_somente_zero_retorna_zero():
    # [0] -> zero não é ímpar
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    # Lista vazia -> 0
    assert double_the_difference([]) == 0


def test_r1_negativo_impar_e_ignorado():
    # -1 é ímpar porém negativo: deve ser ignorado
    assert double_the_difference([-1, -3, -5]) == 0


def test_r1_um_unico_impar_positivo():
    # [5] -> 25
    assert double_the_difference([5]) == 25


def test_r1_apenas_pares_positivos_retorna_zero():
    # [2, 4, 6] -> nenhum ímpar
    assert double_the_difference([2, 4, 6]) == 0


def test_r1_todos_impares_positivos_soma_quadrados():
    # [1, 3, 5] -> 1 + 9 + 25 = 35
    assert double_the_difference([1, 3, 5]) == 35


def test_r1_valor_limite_um_impar():
    # 1 é o menor ímpar positivo -> 1² = 1
    assert double_the_difference([1]) == 1


def test_r1_valor_limite_zero_nao_e_contado():
    # 0 não é ímpar: não deve contribuir
    assert double_the_difference([0, 1]) == 1


def test_r1_valor_limite_menos_um_ignorado():
    # -1 é negativo: ignorado mesmo sendo ímpar
    assert double_the_difference([-1, 1]) == 1


def test_r1_repeticao_de_impares_e_somada():
    # [3, 3] -> 9 + 9 = 18
    assert double_the_difference([3, 3]) == 18


def test_r1_ordem_nao_altera_resultado():
    # [3, 1, 2] e [2, 1, 3] -> 10
    assert double_the_difference([3, 1, 2]) == 10
    assert double_the_difference([2, 1, 3]) == 10


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([1, 3, 2, 0], 10),
        ([-1, -2, 0], 0),
        ([9, -2], 81),
        ([0], 0),
        ([], 0),
    ],
)
def test_r1_exemplos_da_especificacao(entrada, esperado):
    # Casos explícitos listados na docstring
    assert double_the_difference(entrada) == esperado
