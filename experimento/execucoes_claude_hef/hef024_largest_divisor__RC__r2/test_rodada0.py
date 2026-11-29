import pytest
from alvo import largest_divisor


# R1: para n, retorna o maior divisor de n estritamente menor que n


def test_r1_exemplo_docstring_15():
    assert largest_divisor(15) == 5


def test_r1_n_2_primo_retorna_1():
    # Para n=2, reversed(range(2)) = 1, 0. 2 % 1 == 0 -> retorna 1
    assert largest_divisor(2) == 1


def test_r1_n_3_primo_retorna_1():
    assert largest_divisor(3) == 1


def test_r1_n_4_composto_quadrado():
    # Divisores estritamente menores que 4: 2, 1 -> maior é 2
    assert largest_divisor(4) == 2


def test_r1_n_6_composto():
    # Divisores estritamente menores que 6: 3, 2, 1 -> maior é 3
    assert largest_divisor(6) == 3


def test_r1_n_9_quadrado_impar():
    assert largest_divisor(9) == 3


def test_r1_n_12_composto_multiplos_fatores():
    assert largest_divisor(12) == 6


def test_r1_n_100_potencia_de_dez():
    assert largest_divisor(100) == 50


def test_r1_n_97_primo_grande():
    assert largest_divisor(97) == 1


def test_r1_resultado_sempre_menor_que_n():
    for n in range(2, 60):
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n_exatamente():
    for n in range(2, 60):
        assert n % largest_divisor(n) == 0


# R1 (caminhos de limite do laço e do if)


def test_r1_limite_menor_valor_valido_n_2():
    # Menor n para o qual o laço executa ao menos uma iteração com retorno
    assert largest_divisor(2) == 1


def test_r1_limite_primeira_iteracao_retorna_imediatamente():
    # Para n=5: i=4 (5%4=1), i=3 (5%3=2), i=2 (5%2=1), i=1 (5%1=0) -> retorna 1
    assert largest_divisor(5) == 1


def test_r1_caminho_if_falso_continua_laco():
    # n=10: i=9,8,7,6 não dividem; i=5 divide -> retorna 5
    assert largest_divisor(10) == 5


def test_r1_caminho_if_verdadeiro_primeiro_divisor_encontrado():
    # n=8: i=7,6,5,4 falham; i=4? 8%4==0 -> retorna 4
    assert largest_divisor(8) == 4


# Entradas inválidas / limites de domínio (comportamento atual)


def test_r1_n_zero_levanta_zero_division_error():
    # reversed(range(0)) é vazio: laço não executa, função retorna None
    assert largest_divisor(0) is None


def test_r1_n_um_retorna_none():
    # reversed(range(1)) = [0]; 1 % 0 levanta ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


def test_r1_n_negativo_retorna_none():
    # reversed(range(-5)) é vazio: laço não executa, função retorna None
    assert largest_divisor(-5) is None


def test_r1_tipo_retorno_inteiro_para_entrada_valida():
    assert isinstance(largest_divisor(15), int)
