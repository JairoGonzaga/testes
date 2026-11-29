import pytest

from alvo import fibfib


# R1 — Casos base da sequência


def test_r1_caso_base_n_zero_retorna_zero():
    assert fibfib(0) == 0


def test_r1_caso_base_n_um_retorna_zero():
    assert fibfib(1) == 0


def test_r1_caso_base_n_dois_retorna_um():
    assert fibfib(2) == 1


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 — Recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3) para n >= 3


def test_r1_recorrencia_n_tres_retorna_um():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recorrencia_n_quatro_retorna_dois():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_recorrencia_n_seis_retorna_sete():
    # fibfib(6) = fibfib(5) + fibfib(4) + fibfib(3) = 4 + 2 + 1
    assert fibfib(6) == 7


def test_r1_recorrencia_n_sete_retorna_treze():
    # fibfib(7) = fibfib(6) + fibfib(5) + fibfib(4) = 7 + 4 + 2
    assert fibfib(7) == 13


def test_r1_recorrencia_n_nove_retorna_44():
    # fibfib(9) = fibfib(8) + fibfib(7) + fibfib(6) = 24 + 13 + 7
    assert fibfib(9) == 44


def test_r1_recorrencia_n_dez_retorna_81():
    # fibfib(10) = fibfib(9) + fibfib(8) + fibfib(7) = 44 + 24 + 13
    assert fibfib(10) == 81


# R1 — Valores-limite da fronteira dos casos base (n = 2 e n = 3)


def test_r1_limite_fronteira_entre_caso_base_e_recorrencia():
    # n == 2 é caso base (retorna 1); n == 3 é o primeiro valor pela recorrência
    assert fibfib(2) == 1
    assert fibfib(3) == 1


# R1 — Sequência completa dos primeiros termos


@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 0),
        (2, 1),
        (3, 1),
        (4, 2),
        (5, 4),
        (6, 7),
        (7, 13),
        (8, 24),
        (9, 44),
        (10, 81),
    ],
)
def test_r1_sequencia_primeiros_termos(n, esperado):
    assert fibfib(n) == esperado


# R1 — Entradas inválidas: o código não as trata explicitamente.
# Para n negativo a recursão não possui caso base e termina por RecursionError.


def test_r1_entrada_negativa_nao_tratada_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)


def test_r1_entrada_negativa_grande_nao_tratada_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-5)
