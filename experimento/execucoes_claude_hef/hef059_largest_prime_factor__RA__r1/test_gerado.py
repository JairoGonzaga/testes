import pytest
from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, não primo).

def test_r1_docstring_exemplo_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_docstring_exemplo_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_simples_dois_fatores_primos():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_composto_quadrado_de_primo():
    # 9 = 3^2 -> 3
    assert largest_prime_factor(9) == 3


def test_r1_menor_composto_quatro():
    # 4 = 2^2 -> 2 (limite inferior de composto)
    assert largest_prime_factor(4) == 2


def test_r1_potencia_de_dois_grande():
    # 2^20 -> 2
    assert largest_prime_factor(2**20) == 2


def test_r1_potencia_de_primo_impar():
    # 3^5 = 243 -> 3
    assert largest_prime_factor(243) == 3


def test_r1_produto_de_primos_distintos():
    # 2 * 3 * 5 * 7 = 210 -> 7
    assert largest_prime_factor(210) == 7


def test_r1_maior_fator_no_inicio_da_busca():
    # 2 * 1000003 -> 1000003 (fator grande, primo)
    assert largest_prime_factor(2 * 1000003) == 1000003


def test_r1_maior_fator_primo_grande_ao_quadrado():
    # 101 * 101 = 10201 -> 101
    assert largest_prime_factor(101 * 101) == 101


def test_r1_resultado_sempre_primo_e_divisor():
    # Propriedade: resultado divide n e é primo
    n = 13195
    result = largest_prime_factor(n)
    assert n % result == 0
    assert all(result % d != 0 for d in range(2, result))


# Limites de entrada

def test_r1_limite_n_igual_a_dois():
    # n = 2 é primo (fora da pré-condição), mas o código devolve 2
    assert largest_prime_factor(2) == 2


def test_r1_limite_n_igual_a_tres():
    # n = 3 é primo (fora da pré-condição), código devolve 3
    assert largest_prime_factor(3) == 3


def test_r1_limite_n_igual_a_um_devolve_um():
    # n = 1 está fora da pré-condição (n > 1); código devolve o valor inicial 1
    assert largest_prime_factor(1) == 1


def test_r1_limite_n_zero_devolve_um():
    # n = 0: o laço range(2, 1) é vazio -> devolve 1
    assert largest_prime_factor(0) == 1


def test_r1_entrada_negativa_devolve_um():
    # n negativo: range(2, n+1) é vazio -> devolve 1
    assert largest_prime_factor(-10) == 1


def test_r1_entrada_negativa_pequena_devolve_um():
    # n = -1: range(2, 0) vazio -> 1
    assert largest_prime_factor(-1) == 1


# Caminhos de is_prime (k < 2, laço com retorno False, retorno True)

def test_r1_is_prime_caminho_k_menor_que_dois_via_n_um():
    # n = 1 gera j no range(2, 2) vazio: is_prime nunca é chamada -> 1
    assert largest_prime_factor(1) == 1


def test_r1_is_prime_retorna_false_para_composto_divisor():
    # n = 15: j=3 e j=5 são primos e divisores; j=15 composto -> False
    # Garante que composto divisor não entra no máximo
    assert largest_prime_factor(15) == 5


def test_r1_is_prime_retorna_true_para_primo_divisor():
    # n = 14 = 2 * 7 -> 7 é primo e divisor
    assert largest_prime_factor(14) == 7


def test_r1_is_prime_composto_nao_contribui_como_maior():
    # n = 12: divisores 2,3,4,6,12; primos 2,3 -> 3
    assert largest_prime_factor(12) == 3


def test_r1_is_prime_ignora_composto_maior_que_primo_menor():
    # n = 30: divisores primos 2,3,5; composto 6,10,15,30 ignorado -> 5
    assert largest_prime_factor(30) == 5


# Ramo max(largest, j) — atualização e não atualização

def test_r1_max_atualiza_quando_primo_novo_e_maior():
    # n = 2 * 5 = 10 -> primos 2, 5; largest atualizado para 5
    assert largest_prime_factor(10) == 5


def test_r1_max_mantem_quando_primo_novo_e_menor():
    # n = 3 * 7 = 21: 3 encontrado antes de 7; ordem crescente, 7 prevalece
    assert largest_prime_factor(21) == 7


def test_r1_max_com_primo_repetido_nao_altera():
    # n = 3^3 = 27: 3 aparece repetidamente, resultado permanece 3
    assert largest_prime_factor(27) == 3


# Ramo `if n % j == 0` — divisor vs. não divisor

def test_r1_nao_divisor_primo_ignorado():
    # n = 9: j=2 é primo mas não divide 9 -> ignorado; resultado 3
    assert largest_prime_factor(9) == 3


def test_r1_divisor_primo_unico_e_o_proprio_n_primo():
    # n = 7 (primo, fora da pré-condição): j=7 divide e é primo -> 7
    assert largest_prime_factor(7) == 7


# Valor-limite: laço até n inclusive (range(2, n + 1))

def test_r1_limite_superior_do_laco_inclui_n_primo():
    # n = 13 (primo): j = n incluído -> 13
    assert largest_prime_factor(13) == 13


def test_r1_limite_superior_do_laco_inclui_n_quadrado_primo():
    # n = 25 = 5^2: j = 5 incluído -> 5
    assert largest_prime_factor(25) == 5


# Valor-limite do is_prime: range(2, k - 1)

def test_r1_is_prime_k_quatro_composto():
    # n = 4: j=4 composto -> não entra; primo 2 -> 2
    assert largest_prime_factor(4) == 2


def test_r1_is_prime_k_tres_primo_limite_superior_do_range():
    # n = 6: j=3 é primo, range(2, 2) de is_prime(3) vazio -> True -> 3
    assert largest_prime_factor(6) == 3


def test_r1_is_prime_k_dois_primo_menor_primo():
    # n = 2 (fora da pré-condição): j=2 is_prime -> True -> 2
    assert largest_prime_factor(2) == 2


# Valores grandes (regressão de desempenho/comportamento)

def test_r1_numero_grande_composto_por_primos_conhecidos():
    # 600851475143 = 71 * 839 * 1471 * 6857 -> 6857
    assert largest_prime_factor(600851475143) == 6857


def test_r1_potencia_de_tres_grande():
    # 3^12 = 531441 -> 3
    assert largest_prime_factor(3**12) == 3
