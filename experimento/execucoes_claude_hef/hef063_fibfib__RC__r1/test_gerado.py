import pytest

from alvo import fibfib


# R1 - Casos base da sequência
def test_r1_caso_base_n0_retorna_0():
    assert fibfib(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fibfib(1) == 0


def test_r1_caso_base_n2_retorna_1():
    assert fibfib(2) == 1


# R1 - Exemplos da docstring
def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 - Recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3) para n >= 3
def test_r1_recorrencia_n3():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recorrencia_n4():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_recorrencia_n6():
    # fibfib(6) = fibfib(5) + fibfib(4) + fibfib(3) = 4 + 2 + 1
    assert fibfib(6) == 7


def test_r1_recorrencia_n7():
    # fibfib(7) = fibfib(6) + fibfib(5) + fibfib(4) = 7 + 4 + 2
    assert fibfib(7) == 13


def test_r1_recorrencia_n9():
    # fibfib(9) = fibfib(8) + fibfib(7) + fibfib(6) = 24 + 13 + 7
    assert fibfib(9) == 44


def test_r1_recorrencia_n10():
    # fibfib(10) = fibfib(9) + fibfib(8) + fibfib(7) = 44 + 24 + 13
    assert fibfib(10) == 81


def test_r1_recorrencia_n12():
    assert fibfib(12) == 274


# R1 - Valores-limite dos dois lados de cada comparação (n == 0, n == 1, n == 2)
def test_r1_limite_logo_abaixo_do_caso_base_n3_nao_usa_atalho():
    # Primeiro valor que cai no ramo recursivo
    assert fibfib(3) == 1


def test_r1_limite_n2_nao_entra_na_recursao():
    assert fibfib(2) == 1


def test_r1_limite_n1_nao_entra_na_recursao():
    assert fibfib(1) == 0


def test_r1_limite_n0_nao_entra_na_recursao():
    assert fibfib(0) == 0


# R1 - Entradas inválidas (comportamento atual: valores negativos não são tratados)
def test_r1_entrada_negativa_menos1_causa_recursao_infinita():
    # Sem caso base para n < 0, a recursão não termina; o código atual
    # levanta RecursionError. Fixa o comportamento atual.
    with pytest.raises(RecursionError):
        fibfib(-1)


def test_r1_entrada_negativa_menos5_causa_recursao_infinita():
    with pytest.raises(RecursionError):
        fibfib(-5)


# R1 - Entrada de tipo não inteiro: o código não valida tipo
def test_r1_entrada_float_inteiro_equivalente_nao_e_tratada_como_int():
    # 2.0 == 2 em Python, então cai no caso base n == 2 e retorna 1
    assert fibfib(2.0) == 1


def test_r1_entrada_float_nao_inteiro_causa_recursao_infinita():
    # 2.5 nunca é igual a 0, 1 ou 2 e a recursão desce indefinidamente
    with pytest.raises(RecursionError):
        fibfib(2.5)


def test_r1_entrada_none_levanta_type_error():
    # None não é comparável com int via subtração na recursão
    with pytest.raises(TypeError):
        fibfib(None)
