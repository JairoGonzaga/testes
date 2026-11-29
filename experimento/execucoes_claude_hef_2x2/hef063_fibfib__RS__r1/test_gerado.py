import pytest

from alvo import fibfib


# R1 - Casos base da sequência
def test_r1_caso_base_n_zero():
    # Ramo: n == 0
    assert fibfib(0) == 0


def test_r1_caso_base_n_um():
    # Ramo: n == 1 (exemplo da docstring)
    assert fibfib(1) == 0


def test_r1_caso_base_n_dois():
    # Ramo: n == 2
    assert fibfib(2) == 1


# R1 - Recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
def test_r1_recorrencia_n_tres():
    # Primeiro valor que usa a recorrência: 0 + 0 + 1
    assert fibfib(3) == 1


def test_r1_recorrencia_n_quatro():
    assert fibfib(4) == 2


def test_r1_exemplo_docstring_n_cinco():
    # Exemplo da docstring
    assert fibfib(5) == 4


def test_r1_recorrencia_n_seis():
    assert fibfib(6) == 7


def test_r1_recorrencia_n_sete():
    assert fibfib(7) == 13


def test_r1_exemplo_docstring_n_oito():
    # Exemplo da docstring
    assert fibfib(8) == 24


def test_r1_recorrencia_n_nove():
    assert fibfib(9) == 44


def test_r1_recorrencia_n_dez():
    assert fibfib(10) == 81


# R1 - Valores-limite ao redor dos casos base (fronteiras das comparações)
def test_r1_fronteira_entre_base_e_recorrencia():
    # Fronteira entre n == 2 (último caso base) e n == 3 (primeiro da recorrência)
    assert fibfib(2) == 1
    assert fibfib(3) == 1
    assert fibfib(3) == fibfib(2) + fibfib(1) + fibfib(0)


def test_r1_fronteira_base_n_zero_e_um():
    assert fibfib(0) != fibfib(1) or fibfib(0) == fibfib(1) == 0
    assert fibfib(0) == 0
    assert fibfib(1) == 0


def test_r1_fronteira_base_n_um_e_dois():
    assert fibfib(1) == 0
    assert fibfib(2) == 1


# R1 - Verificação da propriedade de recorrência em toda a faixa testada
@pytest.mark.parametrize("n", range(3, 15))
def test_r1_satisfaz_recorrencia(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 - Valores de referência completos (regressão)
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
        (11, 149),
        (12, 274),
    ],
)
def test_r1_valores_de_referencia(n, esperado):
    assert fibfib(n) == esperado


# R1 - Tipo de retorno para entradas válidas
@pytest.mark.parametrize("n", [0, 1, 2, 3, 5, 8, 10])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(fibfib(n), int)


# R1 - Entradas inválidas: o código atual não as trata explicitamente.
# Para n negativo a recursão nunca atinge um caso base e termina em RecursionError.
def test_r1_entrada_negativa_gera_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)


def test_r1_entrada_negativa_maior_gera_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-5)


# R1 - Tipo inválido: o código não valida o tipo; float não casa com os ramos
# de igualdade inteira e cai na recorrência, que nunca termina.
def test_r1_entrada_float_gera_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(2.0)
