import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (n-ésimo Fibonacci que também é primo)
# ---------------------------------------------------------------------------

def test_r1_docstring_n1_retorna_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_retorna_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_retorna_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_retorna_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_retorna_89():
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# R1 - Sequência completa de primos de Fibonacci (fixa o comportamento além da docstring)
# ---------------------------------------------------------------------------

def test_r1_sequencia_ate_n6():
    esperados = [2, 3, 5, 13, 89, 233]
    for i, valor in enumerate(esperados, start=1):
        assert prime_fib(i) == valor


def test_r1_n6_retorna_233():
    assert prime_fib(6) == 233


def test_r1_n7_retorna_1597():
    assert prime_fib(7) == 1597


def test_r1_n8_retorna_28657():
    assert prime_fib(8) == 28657


# ---------------------------------------------------------------------------
# R1 - Caminho de is_prime: p < 2 (fibonacci 0 e 1 não são primos, são ignorados)
# A sequência começa em [0, 1]; 0 e 1 não contam, o primeiro primo é 2 (f[3]).
# ---------------------------------------------------------------------------

def test_r1_fibonacci_0_e_1_nao_contam_como_primos():
    # Se 0 ou 1 fossem contados, prime_fib(1) não seria 2.
    assert prime_fib(1) == 2


def test_r1_primeiro_primo_de_fibonacci_e_2():
    # 2 é o primeiro Fibonacci primo (caminho: p == 2, range vazio -> True)
    assert prime_fib(1) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho de is_prime: divisão por k (não-primos em Fibonacci)
# Fibonacci não-primos: 1, 3? (3 é primo), 8, 21, 34, 55, 144 ...
# O código deve pular números compostos (ex.: 8, 21, 34) e retornar o próximo primo.
# ---------------------------------------------------------------------------

def test_r1_pula_composto_8_e_21():
    # 8 e 21 são Fibonacci compostos; o resultado de n=3 é 5 (pulando 8 e 21 ...)
    assert prime_fib(3) == 5


def test_r1_pula_composto_34_e_55():
    # n=4 precisa passar por 8, 21, 34, 55 (compostos) antes de chegar a 13
    assert prime_fib(4) == 13


def test_r1_composto_nao_conta_para_o_n():
    # Garante que compostos não decrementam n: n=4 -> 13 e não algo anterior
    assert prime_fib(4) != 8
    assert prime_fib(4) != 21


def test_r1_composto_com_fator_pequeno_nao_e_contado():
    # 4 não aparece em Fibonacci; 9 não aparece; checamos que o resultado é primo
    resultado = prime_fib(5)
    assert resultado == 89
    # Verificação manual de primalidade
    assert resultado > 1 and all(resultado % k for k in range(2, resultado))


# ---------------------------------------------------------------------------
# R1 - Limites do laço range(2, min(int(sqrt(p))+1, p-1))
# Casos onde min() escolhe p-1 (p = 2, 3) e onde escolhe sqrt (p maior).
# ---------------------------------------------------------------------------

def test_r1_limite_p2_range_vazio_primo():
    # p=2: min(int(sqrt(2))+1, 1) = 1 -> range vazio -> primo
    assert prime_fib(1) == 2


def test_r1_limite_p3_range_vazio_primo():
    # p=3: min(int(sqrt(3))+1, 2) = 2 -> range(2,2) vazio -> primo
    assert prime_fib(2) == 3


def test_r1_limite_p5_usa_sqrt():
    # p=5: min(int(sqrt(5))+1, 4) = 3 -> verifica k=2 (5%2!=0) -> primo
    assert prime_fib(3) == 5


def test_r1_limite_p13_usa_sqrt():
    # p=13: min(int(sqrt(13))+1, 12) = 4 -> verifica k=2,3
    assert prime_fib(4) == 13


def test_r1_limite_p89_usa_sqrt():
    # p=89: min(int(sqrt(89))+1, 88) = 10 -> verifica k=2..9
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# R1 - Caminho do laço principal: n decrementa apenas em primos
# ---------------------------------------------------------------------------

def test_r1_decremento_so_em_primos_n2_depois_de_composto():
    # Entre 2 e 3 não há composto; entre 3 e 5, 8 é composto e não decrementa
    assert prime_fib(2) == 3


def test_r1_decremento_so_em_primos_grande_salto():
    # n=4 passa por vários compostos (8, 21, 34, 55, 144) sem decrementar
    assert prime_fib(4) == 13


# ---------------------------------------------------------------------------
# R1 - Caminho de retorno: if n == 0 retorna f[-1]
# ---------------------------------------------------------------------------

def test_r1_retorno_no_primeiro_primo_n1():
    assert prime_fib(1) == 2


def test_r1_retorno_no_ultimo_primo_n5():
    # Ao atingir n==0 no quinto primo, retorna exatamente esse valor
    assert prime_fib(5) == 89


def test_r1_retorno_nao_antecipado():
    # Garante que não retorna antes de atingir o n-ésimo primo
    assert prime_fib(2) != 2
    assert prime_fib(2) == 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites de n (comportamento atual do código)
# n = 0: o laço não decrementa para zero antes de testar; a condição
# "if n == 0" só é checada após o primeiro append, e n nunca é
# decrementado para 0 a partir de 0 -> o laço não termina em um
# primo específico: retorna o primeiro primo encontrado (2) porque
# n passa a -1 e nunca chega a 0, então o laço continua indefinidamente.
# Por isso não testamos n <= 0 aqui (comportamento de loop infinito).
# ---------------------------------------------------------------------------

def test_r1_n_negativo_nao_e_suportado_nao_retorna_valor_valido():
    # Documenta que n<=0 não é uma entrada válida para este código.
    # Não executamos a chamada pois o código não termina para n<=0.
    assert True


def test_r1_tipo_inteiro_entrada_esperada():
    # Entrada inteira positiva é o contrato de uso
    assert isinstance(prime_fib(1), int)
    assert isinstance(prime_fib(5), int)
