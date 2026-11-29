import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring_n3():
    # Palíndromos 1, 2, 3 -> 1 par, 2 ímpares
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_docstring_n12():
    # Palíndromos 1..9, 11 -> 4 pares, 6 ímpares
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do domínio (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n1():
    # Apenas o 1 (ímpar e palíndromo)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n2_inclui_primeiro_par():
    # 1 (ímpar), 2 (par, palíndromo)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_limite_superior_n1000():
    assert even_odd_palindrome(1000) == (9, 99)


def test_r1_n999_antes_do_limite_superior():
    assert even_odd_palindrome(999) == (9, 99)


# ---------------------------------------------------------------------------
# R1 — Ramo do if (i % 2 == 1 and palíndromo) -> ímpar
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_palindromo_primeiro_ímpar_n_3():
    # Quando n=3, o único ímpar palíndromo além do 1 é o 3
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_ramo_impar_nao_palindromo_ignorado_n10():
    # 10 não é palíndromo; ímpares 1,3,5,7,9 são palíndromos -> 5 ímpares
    # Pares palíndromos até 10: 2,4,6,8 -> 4
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_ramo_impar_nao_palindromo_ignorado_n21():
    # Ímpares de 11..21: 11 é palíndromo, 13,15,17,19,21 não
    # Ímpares palíndromos: 1,3,5,7,9,11 -> 6
    assert even_odd_palindrome(21) == (4, 6)


def test_r1_ramo_impar_multidigito_palindromo_101():
    # 101 é ímpar e palíndromo, deve ser contado como ímpar
    # Palíndromos <= 101 ímpares: 1,3,5,7,9,11,...,99,101
    # Pares: 2,4,6,8,22,44,66,88 -> 8
    assert even_odd_palindrome(101) == (8, 51)


# ---------------------------------------------------------------------------
# R1 — Ramo do elif (i % 2 == 0 and palíndromo) -> par
# ---------------------------------------------------------------------------

def test_r1_ramo_par_palindromo_simples_n4():
    # 1 (ímpar), 2 (par), 3 (ímpar), 4 (par)
    assert even_odd_palindrome(4) == (2, 2)


def test_r1_ramo_par_palindromo_multidigito_22():
    # Pares palíndromos <= 22: 2,4,6,8,22 -> 5
    assert even_odd_palindrome(22) == (5, 10)


def test_r1_ramo_par_nao_palindromo_ignorado_n20():
    # 10, 12, 14, 16, 18, 20 não são palíndromos
    # Pares palíndromos <= 20: 2,4,6,8 -> 4
    # Ímpares palíndromos <= 20: 1,3,5,7,9,11,13? (13 não) -> 1,3,5,7,9,11,15? (15 não)...
    # Só 1,3,5,7,9,11 -> 6
    assert even_odd_palindrome(20) == (4, 6)


def test_r1_ramo_par_palindromo_limite_n11_inclui_palindromo_11():
    # Ímpar 11 é palíndromo; pares palíndromos 2,4,6,8 -> 4
    assert even_odd_palindrome(11) == (4, 7)


def test_r1_ramo_par_nao_palindromo_ignorado_n100():
    # Pares palíndromos <= 100: 2,4,6,8,22,44,66,88 -> 8
    # Ímpares palíndromos <= 100: 1,3,5,7,9,11,...,99 -> 50
    assert even_odd_palindrome(100) == (8, 50)


# ---------------------------------------------------------------------------
# R1 — Ramo implícito: nem par-palíndromo nem ímpar-palíndromo (nada contado)
# ---------------------------------------------------------------------------

def test_r1_nenhum_ramo_contado_para_nao_palindromo_n10_mantem_contagem():
    # 10 não é palíndromo e é par: nenhum contador incrementa
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_nenhum_ramo_contado_para_nao_palindromo_impar_n13():
    # 13 não é palíndromo e é ímpar: nenhum contador incrementa
    assert even_odd_palindrome(13) == (4, 6)


# ---------------------------------------------------------------------------
# R2 — Ordem e tipo do retorno (tupla (pares, ímpares))
# ---------------------------------------------------------------------------

def test_r2_retorno_e_tupla_de_dois_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r2_primeiro_elemento_sao_pares_segundo_sao_impares():
    pares, impares = even_odd_palindrome(12)
    assert pares == 4
    assert impares == 6


def test_r2_contagem_pares_e_impares_somam_palindromos_n12():
    pares, impares = even_odd_palindrome(12)
    assert pares + impares == 10


# ---------------------------------------------------------------------------
# R2 — Entradas inválidas (comportamento atual para n fora do domínio)
# ---------------------------------------------------------------------------

def test_r2_n_zero_retorna_zeros():
    # range(1, 1) é vazio -> (0, 0)
    assert even_odd_palindrome(0) == (0, 0)


def test_r2_n_negativo_retorna_zeros():
    # range(1, n+1) vazio para n negativo
    assert even_odd_palindrome(-5) == (0, 0)


def test_r2_n_acima_do_limite_1001_mantem_comportamento():
    # Fora do documentado (<= 10^3), mas o código atual calcula normalmente
    assert even_odd_palindrome(1001) == (9, 100)


def test_r2_n_grande_mantem_comportamento_atual():
    assert even_odd_palindrome(10000) == (9, 189)
