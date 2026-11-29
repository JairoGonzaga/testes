import pytest
from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, n não primo).

def test_r1_exemplo_docstring_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_docstring_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_simples_dois_primos_distintos():
    # 15 = 3 * 5 -> maior primo é 5
    assert largest_prime_factor(15) == 5


def test_r1_quadrado_de_primo():
    # 9 = 3^2 -> primo 3
    assert largest_prime_factor(9) == 3


def test_r1_potencia_de_primo_maior_que_dois():
    # 27 = 3^3 -> primo 3
    assert largest_prime_factor(27) == 3


def test_r1_produto_de_dois_primos_grandes():
    # 221 = 13 * 17 -> maior primo é 17
    assert largest_prime_factor(221) == 17


def test_r1_primo_grande_como_fator_unico_composto():
    # 2 * 9973 = 19946 -> maior primo é 9973
    assert largest_prime_factor(19946) == 9973


def test_r1_menor_composto_possivel():
    # 4 = 2^2 -> primo 2 (valor-limite inferior de composto)
    assert largest_prime_factor(4) == 2


def test_r1_menor_composto_ímpar():
    # 9 é o menor composto ímpar -> primo 3
    assert largest_prime_factor(9) == 3


def test_r1_potencia_de_dois_grande():
    # 2^20 = 1048576 -> primo 2
    assert largest_prime_factor(2 ** 20) == 2


def test_r1_fator_primo_no_limite_do_loop():
    # 6 = 2 * 3 -> o maior primo (3) é o próprio n // 2
    assert largest_prime_factor(6) == 3


def test_r1_resultado_independe_da_ordem_dos_fatores():
    # 3 * 5 * 7 = 105 -> maior primo é 7
    assert largest_prime_factor(105) == 7


def test_r1_multiplos_fatores_com_repeticao():
    # 2^3 * 3^2 * 5 = 360 -> maior primo é 5
    assert largest_prime_factor(360) == 5


def test_r1_valor_acima_do_maior_primo_do_exemplo():
    # 600851475143 = 71 * 839 * 1471 * 6857 -> maior primo é 6857
    assert largest_prime_factor(600851475143) == 6857


def test_r1_entrada_primo_retorna_one():
    # Fora da pré-condição (n não deve ser primo). Comportamento atual:
    # nenhum divisor primo de n é encontrado além do 1 inicial.
    # Para n primo, o loop encontra j = n como primo, então retorna n.
    assert largest_prime_factor(7) == 7


def test_r1_entrada_dois_retorna_dois():
    # Limite inferior do domínio (n > 1). 2 é primo e é o próprio fator.
    assert largest_prime_factor(2) == 2


def test_r1_entrada_tres_retorna_tres():
    # Primo pequeno ímpar: o próprio n é o maior primo fator.
    assert largest_prime_factor(3) == 3


def test_r1_entrada_um_retorna_um():
    # Fora da pré-condição (n > 1). O laço range(2, 2) é vazio,
    # portanto retorna o valor inicial largest = 1.
    assert largest_prime_factor(1) == 1


def test_r1_entrada_zero_retorna_um():
    # Fora da pré-condição (n > 1). range(2, 1) é vazio -> retorna 1.
    assert largest_prime_factor(0) == 1


def test_r1_entrada_negativa_retorna_um():
    # Fora da pré-condição. range(2, n + 1) é vazio para n < 1 -> retorna 1.
    assert largest_prime_factor(-7) == 1


def test_r1_is_prime_ramo_k_menor_que_dois():
    # Caminho do if k < 2 em is_prime: j = 0 e j = 1 nunca são considerados
    # primos. Para n = 4, o maior primo é 2 (e não 4 ou 1).
    assert largest_prime_factor(4) == 2


def test_r1_is_prime_detecta_divisor_no_limite_superior():
    # is_prime itera até k - 2. Para k = 4, testa i = 2 e detecta o divisor.
    # 8 = 2^3 -> primo 2, confirmando que 4 e 6 não são aceitos como primos.
    assert largest_prime_factor(8) == 2


def test_r1_is_prime_aceita_primo_pequeno_sem_iteracoes_extras():
    # k = 2: range(2, 1) é vazio, is_prime(2) retorna True.
    # 2 * 3 = 6 -> 3 é o maior, 2 é o menor; verifica que 2 é reconhecido.
    assert largest_prime_factor(10) == 5


def test_r1_is_prime_rejeita_composto_com_divisor_de_ordem_media():
    # 49 = 7^2 -> is_prime(49) deve retornar False pelo divisor 7.
    assert largest_prime_factor(49) == 7


def test_r1_largest_atualizado_por_maximo_em_ordem_crescente():
    # 2 * 5 * 11 = 110 -> o maior primo é 11, encontrado após 2 e 5.
    assert largest_prime_factor(110) == 11


def test_r1_largest_mantem_maior_quando_menor_aparece_depois():
    # Como o laço percorre j crescente, o último primo válido é o maior.
    # 3 * 7 = 21 -> maior é 7.
    assert largest_prime_factor(21) == 7


def test_r1_retorno_e_inteiro():
    resultado = largest_prime_factor(13195)
    assert isinstance(resultado, int)
    assert resultado == 29
