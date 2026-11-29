import pytest

from alvo import largest_prime_factor


# ---------------------------------------------------------------------------
# R1 — Retorna o maior fator primo de n (n > 1, não primo)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_13195():
    # Exemplo explícito da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_docstring_2048():
    # Exemplo explícito da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


# ---------------------------------------------------------------------------
# R1 — Caminhos do código atual
# ---------------------------------------------------------------------------

def test_r1_menor_entrada_valida_n2():
    # Limite inferior de n (n > 1). 2 é primo, mas é o menor valor aceito
    # pela função; o código devolve 2.
    assert largest_prime_factor(2) == 2


def test_r1_n3_primo_retorna_o_proprio_valor():
    # Caminho com n primo (fora da premissa da docstring): o laço encontra
    # apenas o próprio 3 como divisor primo.
    assert largest_prime_factor(3) == 3


def test_r1_n4_potencia_de_dois_pequena():
    # 4 = 2^2 -> maior fator primo é 2
    assert largest_prime_factor(4) == 2


def test_r1_n6_dois_primos_distintos():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_n9_quadrado_de_primo_impar():
    # 9 = 3^2 -> maior fator primo é 3
    assert largest_prime_factor(9) == 3


def test_r1_n15_dois_primos_impares():
    # 15 = 3 * 5 -> maior fator primo é 5
    assert largest_prime_factor(15) == 5


def test_r1_n12_primo_menor_no_meio():
    # 12 = 2^2 * 3 -> maior fator primo é 3 (não é o último divisor testado)
    assert largest_prime_factor(12) == 3


def test_r1_n30_tres_primos_distintos():
    # 30 = 2 * 3 * 5 -> maior fator primo é 5
    assert largest_prime_factor(30) == 5


def test_r1_n100_potencia_composta():
    # 100 = 2^2 * 5^2 -> maior fator primo é 5
    assert largest_prime_factor(100) == 5


def test_r1_n97_primo_grande():
    # 97 é primo; o próprio valor é o maior fator primo
    assert largest_prime_factor(97) == 97


def test_r1_n91_composto_com_primo_maior_que_raiz():
    # 91 = 7 * 13 -> maior fator primo é 13
    assert largest_prime_factor(91) == 13


def test_r1_n1000_valor_medio():
    # 1000 = 2^3 * 5^3 -> maior fator primo é 5
    assert largest_prime_factor(1000) == 5


def test_r1_n999_valor_medio_impar():
    # 999 = 3^3 * 37 -> maior fator primo é 37
    assert largest_prime_factor(999) == 37


def test_r1_n600851475143_projeto_euler():
    # 600851475143 = 71 * 839 * 1471 * 6857 -> maior fator primo é 6857
    assert largest_prime_factor(600851475143) == 6857


# ---------------------------------------------------------------------------
# R1 — Valores-limite do predicado is_prime (k < 2, k == 2, k >= 3)
# ---------------------------------------------------------------------------

def test_r1_limite_is_prime_divisor_um_nao_contado():
    # is_prime(1) devolve False pelo ramo k < 2; garante que 1 nunca é
    # escolhido como fator primo. Para n = 4, o resultado deve ser 2.
    assert largest_prime_factor(4) == 2


def test_r1_limite_is_prime_divisor_dois_aceito():
    # is_prime(2): range(2, 1) é vazio, retorna True. Para n = 2 o fator 2 é aceito.
    assert largest_prime_factor(2) == 2


def test_r1_limite_is_prime_divisor_tres_aceito():
    # is_prime(3): range(2, 2) é vazio, retorna True. Para n = 3 o fator 3 é aceito.
    assert largest_prime_factor(3) == 3


def test_r1_limite_is_prime_composto_detectado_no_menor_divisor():
    # is_prime(4): range(2, 3) testa i=2 e encontra divisor -> False.
    # Para n = 8 = 2^3, o divisor composto 4 não deve ser escolhido.
    assert largest_prime_factor(8) == 2


def test_r1_limite_is_prime_composto_com_divisor_no_fim_do_range():
    # is_prime(9): range(2, 8) testa até i=7; 3 divide 9 -> False.
    # Para n = 9 o resultado é 3, não 9.
    assert largest_prime_factor(9) == 3


def test_r1_limite_is_prime_range_termina_em_k_menos_2():
    # is_prime(k) itera apenas até k - 2 (range(2, k - 1)).
    # Para k = 25 (divisível por 5, que é < 24? não: 5 < 24 sim).
    # Caso de borda: n = 25 = 5^2 -> resultado 5.
    assert largest_prime_factor(25) == 5


# ---------------------------------------------------------------------------
# R1 — Valores-limite do laço externo (range(2, n + 1))
# ---------------------------------------------------------------------------

def test_r1_limite_laco_inclui_n_quando_primo():
    # O laço vai até n inclusive (range(2, n + 1)); para n primo, j == n é testado.
    assert largest_prime_factor(7) == 7


def test_r1_limite_laco_nao_inclui_alem_de_n():
    # Para n = 2, o laço percorre apenas j = 2. Um valor acima de n nunca seria testado.
    assert largest_prime_factor(2) == 2


# ---------------------------------------------------------------------------
# R1 — Condição composta "n % j == 0 and is_prime(j)" e max()
# ---------------------------------------------------------------------------

def test_r1_condicao_divisor_nao_primo_ignorado():
    # n = 12: j = 4 divide 12 mas não é primo; o resultado deve ignorá-lo e devolver 3.
    assert largest_prime_factor(12) == 3


def test_r1_condicao_primo_nao_divisor_ignorado():
    # n = 15: j = 2 é primo mas não divide 15; deve ser ignorado.
    assert largest_prime_factor(15) == 5


def test_r1_max_mantem_maior_primo_visto_antes():
    # n = 60 = 2^2 * 3 * 5: primos divisores 2, 3, 5 -> max = 5
    assert largest_prime_factor(60) == 5


def test_r1_max_nao_regride_com_primo_menor_posterior():
    # Para n = 35 = 5 * 7, o laço encontra 5 antes de 7; max mantém 7.
    assert largest_prime_factor(35) == 7


# ---------------------------------------------------------------------------
# R1 — Caminho de inicialização (largest = 1)
# ---------------------------------------------------------------------------

def test_r1_inicializacao_largest_um_quando_nenhum_primo_divide():
    # Não há entrada com n > 1 que deixe largest = 1 ao final, pois n >= 2
    # sempre tem algum fator primo. Verificamos o menor caso para cobrir o
    # caminho de inicialização seguido de atualização.
    assert largest_prime_factor(2) == 2


# ---------------------------------------------------------------------------
# Entradas inválidas / fora da premissa — comportamento atual observado
# (a docstring diz "Assume n > 1"; o código não valida entrada)
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_retorna_um_pelo_comportamento_atual():
    # n = 0: range(2, 1) vazio -> retorna o valor inicial 1.
    assert largest_prime_factor(0) == 1


def test_r1_entrada_um_retorna_um_pelo_comportamento_atual():
    # n = 1: range(2, 2) vazio -> retorna o valor inicial 1.
    assert largest_prime_factor(1) == 1


def test_r1_entrada_negativa_retorna_um_pelo_comportamento_atual():
    # n negativo: range(2, n + 1) vazio -> retorna 1.
    assert largest_prime_factor(-7) == 1


def test_r1_entrada_negativa_grande_retorna_um():
    assert largest_prime_factor(-1000) == 1
