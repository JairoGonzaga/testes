import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_n_3():
    # Palíndromos 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1 e 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos 1..9 e 11 -> pares: 4 (2,4,6,8), ímpares: 6 (1,3,5,7,9,11)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 - Valores-limite do domínio (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_1():
    # Único palíndromo: 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n_2_inclui_primeiro_par():
    # Palíndromos 1, 2 -> pares: 1, ímpares: 1
    assert even_odd_palindrome(2) == (1, 1)




def test_r1_n_10_sem_palindromos_de_dois_digitos():
    # 1..9 são palíndromos -> pares 4, ímpares 5
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n_11_inclui_11_como_impar():
    # 1..9 e 11 -> pares 4, ímpares 6
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n_10_nao_inclui_10():
    # 10 não é palíndromo (não é igual ao reverso "01")
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n_9_fronteira_de_um_digito():
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_n_99_fronteira_de_dois_digitos():
    # 1..9 (4 pares, 5 ímpares) + 11,22,...,99 (4 pares, 5 ímpares)
    assert even_odd_palindrome(99) == (8, 10)


def test_r1_n_100_fronteira_de_tres_digitos():
    # 100 não é palíndromo; resultado igual a n=99
    assert even_odd_palindrome(100) == (8, 10)


def test_r1_n_101_inclui_primeiro_palindromo_de_tres_digitos():
    # 101 é ímpar e palíndromo
    assert even_odd_palindrome(101) == (8, 11)




# ---------------------------------------------------------------------------
# R1 - Caminhos do código (if i%2==1 and palíndromo / elif i%2==0 and palíndromo)
# ---------------------------------------------------------------------------

def test_r1_caminho_impar_palindromo_incrementa_impares():
    # n=1 força apenas o ramo ímpar palíndromo
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_caminho_par_palindromo_incrementa_pares():
    # n=2 força o ramo par palíndromo (2)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_caminho_impar_nao_palindromo_nao_conta():
    # 13 é ímpar e não-palíndromo: não deve contar
    assert even_odd_palindrome(13) == (4, 6)


def test_r1_caminho_par_nao_palindromo_nao_conta():
    # 10, 12 são pares e não-palíndromos: não devem contar
    assert even_odd_palindrome(12) == (4, 6)






def test_r1_caminho_palindromo_de_tres_digitos_impar():
    # 111 ímpar palíndromo
    assert even_odd_palindrome(111) == (8, 12)








# ---------------------------------------------------------------------------
# R2 - Retorno é uma tupla (pares, ímpares), nessa ordem
# ---------------------------------------------------------------------------

def test_r2_retorno_e_tupla_de_dois_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r2_ordem_pares_depois_impares():
    # Para n=3: 1 par? não, 2 é par -> pares=1, ímpares=2
    pares, impares = even_odd_palindrome(3)
    assert pares == 1
    assert impares == 2


def test_r2_valores_nao_negativos():
    pares, impares = even_odd_palindrome(50)
    assert pares >= 0
    assert impares >= 0


def test_r2_soma_igual_ao_total_de_palindromos():
    # Para n=12: 4 + 6 = 10 palíndromos
    pares, impares = even_odd_palindrome(12)
    assert pares + impares == 10


def test_r2_monotonia_nao_decrescente_com_n():
    anterior = even_odd_palindrome(1)
    for n in range(2, 60):
        atual = even_odd_palindrome(n)
        assert atual[0] >= anterior[0]
        assert atual[1] >= anterior[1]
        anterior = atual


# ---------------------------------------------------------------------------
# Entradas inválidas (o código atual não valida: comportamento fixado)
# ---------------------------------------------------------------------------

def test_entrada_zero_retorna_zero_zero():
    # range(1, 1) é vazio
    assert even_odd_palindrome(0) == (0, 0)


def test_entrada_negativa_retorna_zero_zero():
    # range(1, n+1) é vazio para n negativo
    assert even_odd_palindrome(-5) == (0, 0)


def test_entrada_negativa_grande_retorna_zero_zero():
    assert even_odd_palindrome(-1000) == (0, 0)






@pytest.mark.parametrize("entrada", [1.0, 2.5])
def test_entrada_float_levanta_typeerror(entrada):
    # range() não aceita float
    with pytest.raises(TypeError):
        even_odd_palindrome(entrada)


def test_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_palindrome(None)


def test_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_palindrome("12")
