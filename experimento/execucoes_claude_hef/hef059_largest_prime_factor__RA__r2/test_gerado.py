import pytest
from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, não primo).

def test_r1_docstring_exemplo_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_docstring_exemplo_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_menor_possivel():
    # 4 = 2 * 2
    assert largest_prime_factor(4) == 2


def test_r1_composto_dois_primos_distintos():
    # 6 = 2 * 3
    assert largest_prime_factor(6) == 3


def test_r1_composto_com_primo_maior_no_inicio():
    # 15 = 3 * 5
    assert largest_prime_factor(15) == 5


def test_r1_potencia_de_primo_impar():
    # 27 = 3^3
    assert largest_prime_factor(27) == 3


def test_r1_quadrado_de_primo():
    # 49 = 7^2
    assert largest_prime_factor(49) == 7


def test_r1_produto_de_tres_primos():
    # 30 = 2 * 3 * 5
    assert largest_prime_factor(30) == 5


def test_r1_primo_grande_como_fator():
    # 2 * 1000003 = 2000006 (1000003 é primo)
    assert largest_prime_factor(2000006) == 1000003


def test_r1_fator_primo_maior_que_raiz():
    # 2 * 97 = 194; o maior primo (97) é maior que sqrt(194)
    assert largest_prime_factor(194) == 97


def test_r1_potencia_de_dois_grande():
    # 2^20 = 1048576
    assert largest_prime_factor(2 ** 20) == 2


def test_r1_n_igual_a_2_retorna_1():
    # Limite inferior de n: nenhum j em range(2, 3) divide 2 e é primo?
    # 2 é primo e divide 2, então o código retorna 2.
    assert largest_prime_factor(2) == 2


def test_r1_n_igual_a_3_retorna_3():
    # Entrada primo (fora da premissa): código devolve o próprio primo.
    assert largest_prime_factor(3) == 3


def test_r1_n_igual_a_1_retorna_1():
    # Entrada inválida pela premissa (n > 1): código devolve o valor inicial 1.
    assert largest_prime_factor(1) == 1


def test_r1_n_igual_a_0_retorna_1():
    # Entrada inválida: range(2, 1) é vazio, retorna o valor inicial 1.
    assert largest_prime_factor(0) == 1


def test_r1_n_negativo_retorna_1():
    # Entrada inválida: range(2, n + 1) é vazio para n negativo.
    assert largest_prime_factor(-10) == 1


# Caminhos de is_prime (ramificações internas)

def test_r1_is_prime_ramo_k_menor_que_2_via_n_1():
    # Com n = 1 o laço externo não executa; is_prime(k<2) só é atingido com j>=2.
    # Este teste cobre o retorno padrão quando nenhum j é primo divisor.
    assert largest_prime_factor(1) == 1


def test_r1_is_prime_detecta_composto_como_nao_primo():
    # 9 = 3^2; j=9 divide n e não é primo (9 % 3 == 0), 3 é o maior primo.
    assert largest_prime_factor(9) == 3


def test_r1_is_prime_detecta_primo_como_primo():
    # 25 = 5^2; j=5 é primo e divide n.
    assert largest_prime_factor(25) == 5


def test_r1_laco_interno_range_vazio_para_k_3():
    # is_prime(3): range(2, 2) é vazio, retorna True. 3 é fator primo de 9.
    assert largest_prime_factor(3 * 3) == 3


def test_r1_laco_interno_encontra_divisor_em_k_4():
    # is_prime(4): range(2, 3) testa i=2, 4 % 2 == 0 -> False.
    # 12 = 2^2 * 3; o maior primo é 3.
    assert largest_prime_factor(12) == 3


def test_r1_is_prime_false_quando_divisor_no_meio():
    # 35 = 5 * 7; j=35 não é primo (35 % 5 == 0), j=7 é primo.
    assert largest_prime_factor(35) == 7


def test_r1_max_mantem_maior_valor_primo_encontrado():
    # 210 = 2 * 3 * 5 * 7; a ordem de iteração não deve alterar o máximo.
    assert largest_prime_factor(210) == 7


def test_r1_max_nao_regride_com_primos_menores_depois():
    # 2 * 3 * 11 = 66; primos menores (2, 3) aparecem antes do 11.
    assert largest_prime_factor(66) == 11


def test_r1_primo_como_entrada_retorna_proprio_valor():
    # Fora da premissa (n não primo), mas o código devolve n para primos.
    assert largest_prime_factor(97) == 97


def test_r1_tipo_retorno_inteiro():
    assert isinstance(largest_prime_factor(13195), int)
