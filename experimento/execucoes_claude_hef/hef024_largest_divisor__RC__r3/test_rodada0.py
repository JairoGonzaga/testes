import pytest

from alvo import largest_divisor


# R1: para n, retorna o maior divisor de n estritamente menor que n

def test_r1_exemplo_docstring_15_retorna_5():
    assert largest_divisor(15) == 5


def test_r1_n_2_menor_divisor_proprio_e_1():
    # Valor-limite inferior válido: range(2) -> testa i=1
    assert largest_divisor(2) == 1


def test_r1_n_3_primo_retorna_1():
    assert largest_divisor(3) == 1


def test_r1_n_4_quadrado_retorna_2():
    assert largest_divisor(4) == 2


def test_r1_n_6_retorna_3():
    assert largest_divisor(6) == 3


def test_r1_n_9_quadrado_impar_retorna_3():
    assert largest_divisor(9) == 3


def test_r1_n_12_composto_retorna_6():
    assert largest_divisor(12) == 6


def test_r1_n_100_potencia_de_10_retorna_50():
    assert largest_divisor(100) == 50


def test_r1_n_1024_potencia_de_2_retorna_512():
    assert largest_divisor(1024) == 512


def test_r1_n_97_primo_grande_retorna_1():
    assert largest_divisor(97) == 1


def test_r1_resultado_sempre_menor_que_n_para_entradas_validas():
    for n in range(2, 200):
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n_para_entradas_validas():
    for n in range(2, 200):
        assert n % largest_divisor(n) == 0


# R1 (caminho de erro): n = 1 -> range(1) = [0] -> n % 0 levanta ZeroDivisionError

def test_r1_n_1_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


# R1 (caminho sem retorno): n <= 0 -> range(n) vazio -> laço não executa -> retorna None

def test_r1_n_0_retorna_none():
    assert largest_divisor(0) is None


def test_r1_n_negativo_menos_1_retorna_none():
    assert largest_divisor(-1) is None


def test_r1_n_negativo_grande_retorna_none():
    assert largest_divisor(-15) is None


# Fronteira de tipo: o código não valida tipo; floats levantam TypeError no range()

def test_r1_n_float_levanta_type_error():
    with pytest.raises(TypeError):
        largest_divisor(15.0)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        largest_divisor(None)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        largest_divisor("15")
