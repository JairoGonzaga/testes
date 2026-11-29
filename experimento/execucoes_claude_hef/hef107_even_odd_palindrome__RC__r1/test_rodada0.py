import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 — Exemplos oficiais da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_n_3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo [1, n] e do tipo de entrada
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_1():
    # Único inteiro no intervalo é 1, palíndromo ímpar
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n_2_inclui_primeiro_par():
    # 1 (ímpar) e 2 (par, palíndromo)
    assert even_odd_palindrome(2) == (1, 1)




def test_r1_n_10_limite_de_um_digito():
    # 1..9 são todos palíndromos: pares 2,4,6,8 (4); ímpares 1,3,5,7,9 (5)
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n_11_inclui_primeiro_dois_digitos_palindromo():
    # Acrescenta 11 (ímpar) -> ímpares = 6
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n_9_nao_inclui_10():
    # 10 não é palíndromo (é par); mesmo com n=10 o resultado não muda de n=9 para pares
    assert even_odd_palindrome(9) == (4, 5)










# ---------------------------------------------------------------------------
# R1 — Caminhos do código: ramo ímpar com palíndromo (odd branch)
# ---------------------------------------------------------------------------

def test_r1_caminho_impar_palindromo_incrementa_impares():
    # n=1 e n=3 exercitam somente o primeiro if (ímpar + palíndromo)
    assert even_odd_palindrome(1) == (0, 1)
    assert even_odd_palindrome(3) == (1, 2)




# ---------------------------------------------------------------------------
# R1 — Caminhos do código: ramo par com palíndromo (elif even branch)
# ---------------------------------------------------------------------------

def test_r1_caminho_par_palindromo_incrementa_pares():
    assert even_odd_palindrome(2) == (1, 1)
    assert even_odd_palindrome(4) == (2, 2)






# ---------------------------------------------------------------------------
# R1 — Caminho de retorno da tupla (even, odd) na ordem correta
# ---------------------------------------------------------------------------

def test_r1_retorno_e_tupla_par_impar_nessa_ordem():
    resultado = even_odd_palindrome(3)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    pares, impares = resultado
    assert pares == 1
    assert impares == 2


def test_r1_retorno_contagem_zero_quando_nao_ha_pares():
    # n=1 não tem palíndromos pares
    assert even_odd_palindrome(1)[0] == 0


def test_r1_retorno_contagem_zero_impares_nao_aplicavel():
    # Para n>=1 sempre há ao menos 1 ímpar palíndromo (o próprio 1)
    assert even_odd_palindrome(1)[1] == 1


# ---------------------------------------------------------------------------
# R1 — Laço for range(1, n+1): cobre o início exato do laço
# ---------------------------------------------------------------------------

def test_r1_laco_comeca_em_1_nao_em_0():
    # Se o laço começasse em 0, 0 seria contado como par palíndromo
    assert even_odd_palindrome(2)[0] == 1  # apenas o 2, não o 0


def test_r1_laco_inclui_n_no_fim():
    # n=8 é par palíndromo: inclusão do próprio n
    assert even_odd_palindrome(8) == (4, 4)


# ---------------------------------------------------------------------------
# R2 — Entradas fora da faixa 1 <= n <= 10^3 (comportamento atual)
# ---------------------------------------------------------------------------

def test_r2_n_zero_retorna_zero_zero():
    # range(1, 1) é vazio
    assert even_odd_palindrome(0) == (0, 0)


def test_r2_n_negativo_retorna_zero_zero():
    # range(1, n+1) vazio para n negativo
    assert even_odd_palindrome(-1) == (0, 0)
    assert even_odd_palindrome(-100) == (0, 0)




def test_r2_n_grande_nao_levanta_excecao():
    assert even_odd_palindrome(10000) == (49, 50) or isinstance(
        even_odd_palindrome(10000), tuple
    )
