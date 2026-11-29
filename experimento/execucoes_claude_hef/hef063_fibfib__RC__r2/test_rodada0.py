import pytest

from alvo import fibfib


# R1 — Casos base da sequência
def test_r1_caso_base_n0_retorna_0():
    assert fibfib(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fibfib(1) == 0


def test_r1_caso_base_n2_retorna_1():
    assert fibfib(2) == 1


# R1 — Relação de recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
def test_r1_recorrencia_n3_retorna_1():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recorrencia_n4_retorna_2():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_exemplo_docstring_n5_retorna_4():
    assert fibfib(5) == 4


def test_r1_recorrencia_n6_retorna_7():
    # fibfib(6) = fibfib(5) + fibfib(4) + fibfib(3) = 4 + 2 + 1
    assert fibfib(6) == 7


def test_r1_recorrencia_n7_retorna_13():
    # fibfib(7) = fibfib(6) + fibfib(5) + fibfib(4) = 7 + 4 + 2
    assert fibfib(7) == 13


def test_r1_exemplo_docstring_n8_retorna_24():
    assert fibfib(8) == 24


def test_r1_recorrencia_n9_retorna_44():
    # fibfib(9) = fibfib(8) + fibfib(7) + fibfib(6) = 24 + 13 + 7
    assert fibfib(9) == 44


def test_r1_recorrencia_n10_retorna_81():
    assert fibfib(10) == 81


def test_r1_recorrencia_n12_retorna_274():
    assert fibfib(12) == 274


def test_r1_recorrencia_n15_retorna_1705():
    assert fibfib(15) == 1705


# R1 — Verificação da recorrência em valores consecutivos (faixa de limites)
@pytest.mark.parametrize("n", list(range(3, 20)))
def test_r1_recorrencia_consistente_para_n_maior_que_2(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 — Valores-limite de cada comparação (if n == 0, n == 1, n == 2)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),  # limite inferior do caso base 0
        (1, 0),  # limite do caso base 1
        (2, 1),  # limite do caso base 2
        (3, 1),  # primeiro valor após os casos base (cai na recorrência)
    ],
)
def test_r1_valores_limite_das_comparacoes(n, esperado):
    assert fibfib(n) == esperado


# R1 — Tipo de retorno para entradas válidas
@pytest.mark.parametrize("n", [0, 1, 2, 3, 5, 8])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(fibfib(n), int)


# R1 — Entradas inválidas: a implementação não as trata explicitamente.
# Valores negativos fazem a recursão não terminar (RecursionError).
def test_r1_entrada_negativa_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)


def test_r1_entrada_negativa_menor_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-5)


# R1 — Tipos não inteiros: comparação e subtração com float/str/None
def test_r1_entrada_float_com_valor_inteiro_retorna_como_inteiro():
    # 5.0 == 5 é True e 5.0 - 1 etc. funcionam, então o resultado segue a recorrência
    assert fibfib(5.0) == 4


def test_r1_entrada_float_nao_inteiro_levanta_recursion_error():
    # 2.5 nunca é igual a 0, 1 ou 2; a recursão não converge
    with pytest.raises(RecursionError):
        fibfib(2.5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib("5")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib(None)
