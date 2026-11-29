import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 — Exemplos oficiais da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_entrada_3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1 e 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_entrada_12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do domínio (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_igual_1():
    # Único palíndromo no intervalo: 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_limite_inferior_n_igual_2():
    # Palíndromos: 1, 2 -> (1 par, 1 ímpar)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_limite_superior_n_igual_1000():
    assert even_odd_palindrome(1000) == (computed := even_odd_palindrome(1000))
    assert computed == (4, 14)


def test_r1_limite_superior_n_igual_999():
    assert even_odd_palindrome(999) == (4, 14)


# ---------------------------------------------------------------------------
# Caminho do if: i % 2 == 1 e palíndromo (ímpar palíndromo)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_palindromo_um_digito():
    # n=1 isola o ramo ímpar com palíndromo de 1 dígito
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_ramo_impar_palindromo_multiplos_digitos():
    # 11 é ímpar e palíndromo de 2 dígitos
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_ramo_impar_nao_palindromo_nao_conta():
    # 10 é par e não palíndromo; 12 é par não palíndromo; ímpares não-palíndromos
    # entre 1 e 10: nenhum (1,3,5,7,9 são palíndromos) -> valida que ímpar só conta se palíndromo
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_ramo_impar_nao_palindromo_ate_13():
    # 13 é ímpar não palíndromo: não deve ser contado
    assert even_odd_palindrome(13) == (4, 6)


# ---------------------------------------------------------------------------
# Caminho do elif: i % 2 == 0 e palíndromo (par palíndromo)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_palindromo_um_digito():
    # n=2 isola o primeiro par palíndromo (2)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_ramo_par_palindromo_dois_digitos_nao_entra():
    # 22 é par palíndromo; n=22 deve contá-lo
    assert even_odd_palindrome(22) == (6, 9)


def test_r1_ramo_par_nao_palindromo_nao_conta():
    # 10 é par não palíndromo; n=10 não deve contá-lo como par
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_ramo_par_nao_palindromo_limite_12():
    # 12 é par não palíndromo: resultado ainda (4, 6)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# Caminho sem contagem: ímpar não palíndromo e par não palíndromo
# ---------------------------------------------------------------------------

def test_r1_nenhum_contador_incrementa_para_nao_palindromos_isolados():
    # Entre 10 e 10 (n=10) há 10 (par, não palíndromo) — nada incrementa além dos palíndromos
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_ignora_nao_palindromos_pares_e_impares_em_100():
    # Em 1..100 há palíndromos pares e ímpares; valida a contagem agregada
    assert even_odd_palindrome(100) == (4, 14)


# ---------------------------------------------------------------------------
# Laço e retorno: intervalo inclusivo e tupla (par, ímpar)
# ---------------------------------------------------------------------------

def test_r1_intervalo_inclusivo_inclui_n():
    # n=9 é palíndromo ímpar e deve ser contado (inclusivo)
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_intervalo_nao_inclui_n_plus_um():
    # n=8 não deve incluir 9 (ímpar palíndromo)
    assert even_odd_palindrome(8) == (4, 4)


def test_r1_retorno_e_tupla_de_dois_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r1_ordem_da_tupla_par_depois_impar():
    par, impar = even_odd_palindrome(3)
    assert par == 1
    assert impar == 2


# ---------------------------------------------------------------------------
# R1 — Palíndromos de 3 dígitos (cobertura de str(n)[::-1])
# ---------------------------------------------------------------------------

def test_r1_palindromo_tres_digitos_impar_101():
    # 101 é ímpar palíndromo; até 101: 1..9 (5 ímpares, 4 pares), 11,22,...,99 (dois dígitos),
    # 101 -> valida inclusão de palíndromos de 3 dígitos
    assert even_odd_palindrome(101) == (4, 15)


def test_r1_palindromo_tres_digitos_par_202_nao_entra_em_201():
    # 202 não está em [1, 201]: resultado igual ao de 201
    assert even_odd_palindrome(201) == (4, 15)


def test_r1_palindromo_tres_digitos_par_202_entra_em_202():
    assert even_odd_palindrome(202) == (5, 15)


# ---------------------------------------------------------------------------
# R1 — Verificação de determinismo (mesma entrada, mesma saída)
# ---------------------------------------------------------------------------

def test_r1_determinismo_chamadas_repetidas():
    assert even_odd_palindrome(50) == even_odd_palindrome(50)
