import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 — Exemplos da especificação original
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_n3():
    # Palíndromos em 1..3: 1, 2, 3 -> 1 par, 2 ímpares
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n12():
    # Palíndromos em 1..12: 1,2,3,4,5,6,7,8,9,11 -> 4 pares, 6 ímpares
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n1():
    # Único inteiro no intervalo é 1, palíndromo ímpar
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n2_primeiro_par():
    # 1 (ímpar) e 2 (par, palíndromo)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_n9_ultimo_digito_unico():
    # 1..9 são todos palíndromos: pares 2,4,6,8 e ímpares 1,3,5,7,9
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_n10_nao_palindromo_no_limite():
    # 10 não é palíndromo; contagem não muda em relação a n=9
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n11_primeiro_palindromo_com_dois_digitos_impar():
    # 11 é palíndromo ímpar -> incrementa ímpares
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n10_vs_n11_diferenca_apenas_no_11():
    assert even_odd_palindrome(10) != even_odd_palindrome(11)


def test_r1_limite_superior_n1000():
    assert even_odd_palindrome(1000) == (49, 50)


def test_r1_n999_antes_do_limite_superior():
    assert even_odd_palindrome(999) == (49, 50)


def test_r1_n100_fronteira_tres_digitos():
    # Palíndromos de 1 a 100: 1..9 e 11,22,33,...,99 (9 de dois dígitos)
    # Pares: 2,4,6,8 + 22,44,66,88 = 8 ; Ímpares: 1,3,5,7,9 + 11,33,55,77,99 = 10
    assert even_odd_palindrome(100) == (8, 10)


def test_r1_n101_primeiro_palindromo_de_tres_digitos():
    # 101 é palíndromo ímpar
    assert even_odd_palindrome(101) == (8, 11)


def test_r1_n110_inclui_palindromo_par_de_tres_digitos_em_fronteira():
    # 111 ainda não entra; 110 não é palíndromo
    assert even_odd_palindrome(110) == (8, 11)


def test_r1_n111_palindromo_impar_de_tres_digitos():
    assert even_odd_palindrome(111) == (8, 12)


def test_r1_n121_palindromo_impar_recente():
    assert even_odd_palindrome(121) == (8, 13)


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: if (ímpar e palíndromo), elif (par e palíndromo),
#      implícito (não palíndromo) e laço for
# ---------------------------------------------------------------------------

def test_r1_caminho_impar_palindromo_incrementa_impares():
    # n=1 força apenas o ramo ímpar+palíndromo
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_caminho_par_palindromo_incrementa_pares():
    # n=2 força o ramo par+palíndromo
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_caminho_par_nao_palindromo_nao_incrementa():
    # 10 é par e não é palíndromo: nenhum contador muda vs n=9
    assert even_odd_palindrome(10) == even_odd_palindrome(9)


def test_r1_caminho_impar_nao_palindromo_nao_incrementa():
    # 13 é ímpar e não é palíndromo: nenhum contador muda vs n=12
    assert even_odd_palindrome(13) == even_odd_palindrome(12)


def test_r1_caminho_laco_sem_iteracoes_seria_n_zero_mas_fora_do_dominio():
    # n=0 está fora do domínio; o código não levanta erro e range(1,1) é vazio
    assert even_odd_palindrome(0) == (0, 0)


def test_r1_caminho_par_palindromo_com_dois_digitos_22():
    # 22 é par e palíndromo; n=22 deve contar pares extras
    assert even_odd_palindrome(22) == (6, 9)


def test_r1_caminho_impar_palindromo_com_dois_digitos_33():
    assert even_odd_palindrome(33) == (6, 10)


def test_r1_retorno_e_tupla_de_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r1_ordem_do_retorno_pares_primeiro_impares_depois():
    pares, impares = even_odd_palindrome(3)
    assert pares == 1
    assert impares == 2


def test_r1_soma_contadores_igual_total_de_palindromos():
    # Em 1..12 há 10 palíndromos (4 pares + 6 ímpares)
    pares, impares = even_odd_palindrome(12)
    assert pares + impares == 10


def test_r1_monotonia_contadores_nao_decrescem():
    anterior = even_odd_palindrome(1)
    for n in range(2, 60):
        atual = even_odd_palindrome(n)
        assert atual[0] >= anterior[0]
        assert atual[1] >= anterior[1]
        anterior = atual


# ---------------------------------------------------------------------------
# R1 — Entradas fora do domínio documentado (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_retorna_zeros():
    # range(1, n+1) é vazio para n negativo
    assert even_odd_palindrome(-5) == (0, 0)


def test_r1_entrada_zero_retorna_zeros():
    assert even_odd_palindrome(0) == (0, 0)


def test_r1_entrada_acima_do_limite_1001():
    # Fora da nota 1 (<= 10^3), mas o código continua calculando
    assert even_odd_palindrome(1001) == (49, 51)


def test_r1_entrada_nao_inteira_levanta_erro():
    with pytest.raises(TypeError):
        even_odd_palindrome(3.5)


def test_r1_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        even_odd_palindrome("12")


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        even_odd_palindrome(None)
