import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação ascendente (soma primeiro + último ímpar) ou descendente
#       (soma primeiro + último par); a entrada não deve ser alterada.
# ---------------------------------------------------------------------------

def test_r1_exemplo_array_vazio():
    # Exemplo da docstring: array vazio retorna array vazio.
    assert sort_array([]) == []


def test_r1_exemplo_elemento_unico():
    # Exemplo da docstring: um único elemento permanece igual.
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ascendente():
    # Exemplo da docstring: primeiro (2) + último (5) = 7 (ímpar) -> ascendente.
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_descendente():
    # Exemplo da docstring: primeiro (2) + último (6) = 8 (par) -> descendente.
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_r1_soma_impar_ordena_ascendente_com_outro_exemplo():
    # Primeiro (1) + último (4) = 5 (ímpar) -> ascendente.
    assert sort_array([1, 9, 3, 7, 4]) == [1, 3, 4, 7, 9]


def test_r1_soma_par_ordena_descendente_com_outro_exemplo():
    # Primeiro (3) + último (5) = 8 (par) -> descendente.
    assert sort_array([3, 1, 4, 1, 5]) == [5, 4, 3, 1, 1]


def test_r1_soma_zero_eh_par_descendente():
    # Primeiro (0) + último (0) = 0 (par) -> descendente.
    assert sort_array([0, 3, 1, 2, 0]) == [3, 2, 1, 0, 0]


def test_r1_elementos_repetidos_ordenados_corretamente():
    # Primeiro (2) + último (2) = 4 (par) -> descendente, com repetições.
    assert sort_array([2, 5, 2, 5, 2]) == [5, 5, 2, 2, 2]


def test_r1_nao_altera_array_original_soma_impar():
    # A entrada não pode ser modificada (soma ímpar, ascendente).
    original = [2, 4, 3, 0, 1, 5]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_nao_altera_array_original_soma_par():
    # A entrada não pode ser modificada (soma par, descendente).
    original = [2, 4, 3, 0, 1, 5, 6]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_retorna_copia_nova_nao_mesmo_objeto():
    # O resultado é uma cópia, não a própria lista de entrada.
    original = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(original)
    assert resultado is not original


def test_r1_preserva_elementos_mesma_quantidade():
    # A ordenação só reorganiza os elementos; nenhum é perdido ou criado.
    original = [7, 1, 8, 2, 9, 3]
    resultado = sort_array(original)
    assert sorted(resultado) == sorted(original)
    assert len(resultado) == len(original)


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        # Fronteira: dois elementos, soma ímpar -> ascendente.
        ([1, 2], [1, 2]),
        ([2, 1], [1, 2]),
        # Fronteira: dois elementos, soma par -> descendente.
        ([1, 3], [3, 1]),
        ([3, 1], [3, 1]),
    ],
)
def test_r1_fronteira_dois_elementos(entrada, esperado):
    # Valores-limite: array de dois elementos nas duas paridades de soma.
    assert sort_array(entrada) == esperado
