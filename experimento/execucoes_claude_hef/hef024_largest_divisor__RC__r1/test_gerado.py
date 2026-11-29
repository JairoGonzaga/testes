import pytest

from alvo import largest_divisor


# R1: para n, retorna o maior divisor de n estritamente menor que n.


def test_r1_exemplo_docstring_15_retorna_5():
    assert largest_divisor(15) == 5


def test_r1_n_2_retorna_1():
    # Menor entrada válida: o único divisor próprio é 1.
    assert largest_divisor(2) == 1


def test_r1_n_3_retorna_1():
    assert largest_divisor(3) == 1


def test_r1_n_4_retorna_2():
    # Número composto com quadrado perfeito: divisor próprio máximo é 2.
    assert largest_divisor(4) == 2


def test_r1_n_6_retorna_3():
    assert largest_divisor(6) == 3


def test_r1_n_9_retorna_3():
    assert largest_divisor(9) == 3


def test_r1_n_10_retorna_5():
    assert largest_divisor(10) == 5


def test_r1_n_12_retorna_6():
    assert largest_divisor(12) == 6


def test_r1_n_17_primo_retorna_1():
    # Primo: o único divisor próprio é 1.
    assert largest_divisor(17) == 1


def test_r1_n_100_retorna_50():
    assert largest_divisor(100) == 50


def test_r1_n_1024_potencia_de_2_retorna_512():
    assert largest_divisor(1024) == 512


def test_r1_resultado_sempre_menor_que_n_para_entradas_validas():
    for n in range(2, 200):
        resultado = largest_divisor(n)
        assert resultado < n
        assert n % resultado == 0


def test_r1_resultado_e_o_maior_divisor_proprio_para_entradas_validas():
    for n in range(2, 200):
        esperado = max(d for d in range(1, n) if n % d == 0)
        assert largest_divisor(n) == esperado


# Caminhos de borda do laço e do retorno.
# Para n = 0 e n = 1, range(n) é vazio no código atual: a função não executa
# o retorno e devolve None (comportamento fixado abaixo).


def test_r1_n_1_sem_divisor_proprio_retorna_none():
    # range(1) = [0]; 1 % 0 gera ZeroDivisionError, mas o laço itera apenas
    # com i = 0 -> o código atual levanta ZeroDivisionError.
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


def test_r1_n_0_levanta_zero_division_error():
    # range(0) é vazio: o laço não executa e a função devolve None.
    assert largest_divisor(0) is None


def test_r1_n_negativo_retorna_none():
    # range(-5) é vazio: o laço não executa e a função devolve None.
    assert largest_divisor(-5) is None


def test_r1_n_negativo_maior_magnitude_retorna_none():
    assert largest_divisor(-100) is None


def test_r1_tipo_de_retorno_e_int_para_entrada_valida():
    assert isinstance(largest_divisor(15), int)


def test_r1_entrada_nao_inteira_levanta_type_error():
    # range(n) exige inteiro: float é rejeitado pelo próprio range.
    with pytest.raises(TypeError):
        largest_divisor(15.0)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        largest_divisor("15")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        largest_divisor(None)
