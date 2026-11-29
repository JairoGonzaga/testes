import pytest

from alvo import largest_divisor


# R1: para um inteiro n, retorna o maior divisor de n estritamente menor que n.

def test_r1_exemplo_da_docstring_15_retorna_5():
    assert largest_divisor(15) == 5


def test_r1_n_2_retorna_1():
    # Menor entrada positiva com divisor próprio: laço encontra i=1 imediatamente.
    assert largest_divisor(2) == 1


def test_r1_n_3_retorna_1():
    assert largest_divisor(3) == 1


def test_r1_n_4_retorna_2():
    # Primeiro candidato que é divisor não trivial par.
    assert largest_divisor(4) == 2


def test_r1_n_6_retorna_3():
    assert largest_divisor(6) == 3


def test_r1_n_12_retorna_6():
    assert largest_divisor(12) == 6


def test_r1_n_100_retorna_50():
    assert largest_divisor(100) == 50


def test_r1_n_1024_potencia_de_dois_retorna_512():
    assert largest_divisor(1024) == 512


def test_r1_n_primo_grande_retorna_1():
    # Para primos, o único divisor próprio positivo é 1.
    assert largest_divisor(97) == 1


def test_r1_resultado_sempre_menor_que_n_para_varios_valores():
    for n in range(2, 60):
        resultado = largest_divisor(n)
        assert resultado < n
        assert n % resultado == 0


def test_r1_resultado_nunca_e_o_proprio_n():
    for n in (2, 7, 15, 30, 49):
        assert largest_divisor(n) != n


def test_r1_laco_percorre_do_maior_para_o_menor_primeiro_divisor_encontrado():
    # Para 9, i=8,7,6,5,4 não dividem; i=3 divide e é o retorno.
    assert largest_divisor(9) == 3


# Valores-limite do laço: n = 0 e n = 1 e negativos (range vazio ou único i=0).

def test_r1_limite_n_1_levanta_zero_division_error():
    # range(1) = [0]; n % 0 levanta ZeroDivisionError antes de qualquer retorno.
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


def test_r1_limite_n_0_retorna_none():
    # range(0) é vazio: nenhum i é testado e a função cai no fim sem return.
    assert largest_divisor(0) is None


def test_r1_limite_n_negativo_retorna_none():
    # range(-5) é vazio: nenhum i é testado.
    assert largest_divisor(-5) is None


def test_r1_limite_n_negativo_grande_retorna_none():
    assert largest_divisor(-1) is None


# Caminho do if: n % i == 0 verdadeiro (retorno) versus falso (continua o laço).

def test_r1_caminho_if_falso_continua_ate_encontrar_divisor():
    # 10: i=9,8,7,6 não dividem (if falso), i=5 divide (if verdadeiro).
    assert largest_divisor(10) == 5


def test_r1_caminho_if_verdadeiro_retorna_no_primeiro_divisor():
    # 8: i=7,6,5 falsos; i=4 verdadeiro e retorna 4.
    assert largest_divisor(8) == 4


def test_r1_caminho_if_verdadeiro_no_primeiro_candidato():
    # 2: i=1 é o primeiro candidato e divide 2 imediatamente.
    assert largest_divisor(2) == 1
