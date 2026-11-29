import pytest

from alvo import largest_divisor


# R1 - Retorna o maior divisor de n estritamente menor que n

def test_r1_exemplo_da_docstring_15_retorna_5():
    assert largest_divisor(15) == 5


def test_r1_n_2_menor_caso_valido_retorna_1():
    # Limite inferior do caminho de retorno: range(2) = [1, 0]
    assert largest_divisor(2) == 1


def test_r1_n_3_primo_retorna_1():
    assert largest_divisor(3) == 1


def test_r1_n_4_composto_par_retorna_2():
    assert largest_divisor(4) == 2


def test_r1_n_6_retorna_3():
    assert largest_divisor(6) == 3


def test_r1_n_9_quadrado_perfeito_retorna_3():
    assert largest_divisor(9) == 3


def test_r1_n_12_retorna_6():
    assert largest_divisor(12) == 6


def test_r1_n_97_primo_grande_retorna_1():
    assert largest_divisor(97) == 1


def test_r1_n_100_retorna_50():
    assert largest_divisor(100) == 50


def test_r1_n_1024_potencia_de_dois_retorna_512():
    assert largest_divisor(1024) == 512


def test_r1_resultado_e_sempre_menor_que_n_para_casos_validos():
    for n in range(2, 200):
        resultado = largest_divisor(n)
        assert resultado < n
        assert n % resultado == 0


def test_r1_resultado_e_o_maior_divisor_proprio_para_casos_validos():
    for n in range(2, 200):
        resultado = largest_divisor(n)
        for candidato in range(resultado + 1, n):
            assert n % candidato != 0


# R1 - Caminho de exceção: n = 1 faz range(1) = [0] e tenta n % 0

def test_r1_n_1_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


# R1 - Entradas em que o laço termina sem retorno (retorno implícito None)

def test_r1_n_0_range_vazio_retorna_none():
    assert largest_divisor(0) is None


def test_r1_n_negativo_range_vazio_retorna_none():
    assert largest_divisor(-1) is None


def test_r1_n_negativo_grande_retorna_none():
    assert largest_divisor(-15) is None


def test_r1_n_negativo_minus_2_retorna_none():
    assert largest_divisor(-2) is None


# R1 - Fronteira entre valores válidos e casos degenerados

def test_r1_fronteira_entre_1_invalido_e_2_valido():
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)
    assert largest_divisor(2) == 1


def test_r1_fronteira_entre_0_none_e_1_erro():
    assert largest_divisor(0) is None
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


# R1 - Tipos de retorno

def test_r1_retorno_e_inteiro_para_entrada_valida():
    assert isinstance(largest_divisor(15), int)
    assert isinstance(largest_divisor(2), int)


def test_r1_retorno_e_none_para_entrada_nao_positiva():
    assert largest_divisor(0) is None
    assert largest_divisor(-5) is None
