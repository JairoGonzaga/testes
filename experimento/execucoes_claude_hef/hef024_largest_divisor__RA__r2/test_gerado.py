import pytest

from alvo import largest_divisor


# R1 - Para um n dado, retorna o maior divisor de n menor que n.


def test_r1_exemplo_da_docstring():
    # Exemplo documentado: 15 -> 5
    assert largest_divisor(15) == 5


def test_r1_n_composto_par():
    # 12: divisores menores que 12 -> maior é 6
    assert largest_divisor(12) == 6


def test_r1_n_composto_impar():
    # 9: divisores menores que 9 -> maior é 3
    assert largest_divisor(9) == 3


def test_r1_n_quadrado_perfeito():
    # 16: maior divisor menor que 16 -> 8
    assert largest_divisor(16) == 8


def test_r1_potencia_de_dois():
    # 64 -> 32
    assert largest_divisor(64) == 32


def test_r1_n_primo_retorna_1():
    # Para primos, o único divisor próprio é 1
    assert largest_divisor(7) == 1
    assert largest_divisor(13) == 1


def test_r1_menor_entrada_valida_n_2():
    # Limite inferior do laço: n=2 -> range(2) = [1, 0]; 2 % 1 == 0 -> 1
    assert largest_divisor(2) == 1


def test_r1_n_3_limite_proximo_do_inicio():
    # n=3 -> primeiro i testado é 2, 3 % 2 != 0; depois 1 -> retorna 1
    assert largest_divisor(3) == 1


def test_r1_n_4_primeiro_divisor_nao_trivial():
    # n=4 -> i=3 (4%3!=0), i=2 (4%2==0) -> 2
    assert largest_divisor(4) == 2


def test_r1_n_6_divisor_intermediario():
    # 6 -> i=5,4 não divide; i=3 divide -> 3
    assert largest_divisor(6) == 3


def test_r1_n_100():
    # 100 -> 50
    assert largest_divisor(100) == 50


def test_r1_n_grande():
    # Entrada grande: 10**6 -> 500000
    assert largest_divisor(1_000_000) == 500_000


def test_r1_resultado_sempre_menor_que_n_para_entradas_validas():
    for n in range(2, 200):
        assert largest_divisor(n) < n


def test_r1_resultado_sempre_divide_n_para_entradas_validas():
    for n in range(2, 200):
        r = largest_divisor(n)
        assert n % r == 0


def test_r1_n_1_retorna_none():
    # Caso limite: range(1) = [0]; 1 % 0 gera ZeroDivisionError, mas o laço
    # não verifica i=0 como divisor válido. Ver teste abaixo para o
    # comportamento real observado.
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


def test_r1_n_0_levanta_zero_division():
    # range(0) é vazio; o laço não executa e a função retorna None implicitamente
    assert largest_divisor(0) is None


def test_r1_n_negativo_retorna_none():
    # range de número negativo é vazio; a função retorna None implicitamente
    assert largest_divisor(-5) is None


def test_r1_entrada_nao_inteira_levanta_erro():
    # range() exige inteiro; float deve levantar TypeError
    with pytest.raises(TypeError):
        largest_divisor(10.0)


def test_r1_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        largest_divisor("15")


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        largest_divisor(None)
