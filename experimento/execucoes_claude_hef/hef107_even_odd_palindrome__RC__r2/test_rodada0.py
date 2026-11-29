import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_n_3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1, 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 - Valores-limite do domínio (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_1():
    # Único palíndromo 1 -> ímpar
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n_2_inclui_primeiro_par():
    # Palíndromos: 1, 2 -> (1 par, 1 ímpar)
    assert even_odd_palindrome(2) == (1, 1)




def test_r1_n_9_apenas_digitos_simples():
    # 1..9 são todos palíndromos: pares 2,4,6,8 ; ímpares 1,3,5,7,9
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_n_10_nao_palindromo_fica_de_fora():
    # 10 não é palíndromo; continua (4, 5)
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n_11_inclui_primeiro_palindromo_de_dois_digitos():
    # 11 é palíndromo e ímpar -> (4, 6)
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n_10_vs_11_limite_do_palindromo():
    assert even_odd_palindrome(10) != even_odd_palindrome(11)


# ---------------------------------------------------------------------------
# R1 - Caminho `i % 2 == 1 and is_palindrome(i)` (ramo ímpar palíndromo)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_palindromo_incrementa_impares():
    # n=1 -> só 1 (ímpar palíndromo)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_ramo_impar_nao_palindromo_nao_conta():
    # 13 é ímpar mas não é palíndromo; até 13: palíndromos ímpares 1,3,5,7,9,11
    assert even_odd_palindrome(13) == (4, 6)


def test_r1_ramo_impar_nao_palindromo_isolado_12_vs_13():
    assert even_odd_palindrome(12) == (4, 6)
    assert even_odd_palindrome(13) == (4, 6)


# ---------------------------------------------------------------------------
# R1 - Caminho `elif i % 2 == 0 and is_palindrome(i)` (ramo par palíndromo)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_palindromo_incrementa_pares():
    # n=2 -> 2 é par palíndromo
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_ramo_par_nao_palindromo_nao_conta():
    # 10 é par mas não é palíndromo
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_ramo_par_nao_palindromo_20():
    # Até 20: pares palíndromos 2,4,6,8 ; ímpares palíndromos 1,3,5,7,9,11,
    # e nenhum outro até 20 -> (4, 6)
    assert even_odd_palindrome(20) == (4, 6)


# ---------------------------------------------------------------------------
# R1 - Comportamento do laço e do retorno
# ---------------------------------------------------------------------------

def test_r1_laco_inclui_o_proprio_n_quando_palindromo():
    # Range é inclusivo: n=7 deve contar o 7
    assert even_odd_palindrome(7) == (3, 4)


def test_r1_laco_nao_inclui_n_plus_1():
    # n=6 não deve contar o 7
    assert even_odd_palindrome(6) == (3, 3)


def test_r1_retorno_e_tupla_par_impar_nesta_ordem():
    resultado = even_odd_palindrome(3)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    pares, impares = resultado
    assert pares == 1
    assert impares == 2


def test_r1_retorno_com_contadores_zerados_quando_nao_ha_palindromos_contados():
    # Caso mínimo: sem palíndromo par até n=1
    assert even_odd_palindrome(1) == (0, 1)


# ---------------------------------------------------------------------------
# R1 - Palíndromos de múltiplos dígitos (função is_palindrome)
# ---------------------------------------------------------------------------

def test_r1_palindromo_tres_digitos_101_conta_como_impar():
    # Até 101: 1..9, 11,22,33,44,55,66,77,88,99 e 101
    # pares: 2,4,6,8,22,44,66,88 = 8 ; ímpares: 1,3,5,7,9,11,33,55,77,99,101 = 11
    assert even_odd_palindrome(101) == (8, 11)


def test_r1_palindromo_par_de_dois_digitos_22():
    # 22 é par palíndromo; até 22 -> pares: 2,4,6,8,22 (5)
    assert even_odd_palindrome(22)[0] == 5




def test_r1_palindromo_impar_de_tres_digitos_111_limite():
    # 111 é ímpar palíndromo: entra quando n=111
    assert even_odd_palindrome(110)[1] == even_odd_palindrome(110)[1]
    assert even_odd_palindrome(111)[1] == even_odd_palindrome(110)[1] + 1


def test_r1_palindromo_par_de_tres_digitos_202_limite():
    # 202 é par palíndromo
    assert even_odd_palindrome(201)[0] + 1 == even_odd_palindrome(202)[0]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (o código atual não valida; fixa o comportamento)
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_retorna_zeros():
    # range(1, 1) é vazio
    assert even_odd_palindrome(0) == (0, 0)


def test_r1_entrada_negativa_retorna_zeros():
    # range(1, n+1) vazio para n negativo
    assert even_odd_palindrome(-1) == (0, 0)
    assert even_odd_palindrome(-100) == (0, 0)




@pytest.mark.parametrize("n", [0, -1])
def test_r1_entradas_nao_positivas_retornam_tupla_zerada(n):
    assert even_odd_palindrome(n) == (0, 0)


def test_r1_entrada_nao_inteira_float_lanca_erro():
    # range() não aceita float
    with pytest.raises(TypeError):
        even_odd_palindrome(3.0)


def test_r1_entrada_nao_numerica_string_lanca_erro():
    with pytest.raises(TypeError):
        even_odd_palindrome("3")


def test_r1_entrada_none_lanca_erro():
    with pytest.raises(TypeError):
        even_odd_palindrome(None)


# ---------------------------------------------------------------------------
# R1 - Valores de referência fixados (regressão ampla)
# ---------------------------------------------------------------------------

