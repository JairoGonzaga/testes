import pytest

from alvo import fibfib


# R1 — Casos base da recorrência
def test_r1_fibfib_0_retorna_0():
    assert fibfib(0) == 0


def test_r1_fibfib_1_retorna_0():
    assert fibfib(1) == 0


def test_r1_fibfib_2_retorna_1():
    assert fibfib(2) == 1


# R1 — Exemplos da docstring
def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 — Recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (3, 1),   # 1 + 0 + 0
        (4, 2),   # 1 + 1 + 0
        (5, 4),   # 2 + 1 + 1
        (6, 7),   # 4 + 2 + 1
        (7, 13),  # 7 + 4 + 2
    ],
)
def test_r1_recorrencia_valores_intermediarios(n, esperado):
    assert fibfib(n) == esperado


@pytest.mark.parametrize("n", [3, 4, 5, 6, 7, 10, 15])
def test_r1_recorrencia_consistente_com_definicao(n):
    # Verifica a igualdade fibfib(n) == fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 — Sequência cresce conforme a recorrência em valores maiores
def test_r1_valor_maior_segue_recorrencia():
    assert fibfib(10) == fibfib(9) + fibfib(8) + fibfib(7)
