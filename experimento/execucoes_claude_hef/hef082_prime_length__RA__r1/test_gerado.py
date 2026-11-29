import pytest
from alvo import prime_length


# R1 — Retorna True se o comprimento da string for primo, False caso contrário.


# --- Exemplos da docstring ---

def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# --- Caminho l == 0 (string vazia) ---

def test_r1_comprimento_0_retorna_false():
    assert prime_length('') is False


# --- Caminho l == 1 ---

def test_r1_comprimento_1_retorna_false():
    assert prime_length('a') is False


# --- Limite inferior: primeiro primo (l == 2) ---

def test_r1_comprimento_2_primo_menor_retorna_true():
    assert prime_length('ab') is True


# --- Laço for range(2, l): divisor encontrado / não encontrado ---

def test_r1_comprimento_3_primo_sem_divisores_no_laco():
    # range(2, 3) = [2]; 3 % 2 != 0 -> True
    assert prime_length('abc') is True


def test_r1_comprimento_4_composto_divisivel_pelo_menor_primo():
    # range(2, 4) = [2, 3]; 4 % 2 == 0 -> False
    assert prime_length('abcd') is False


def test_r1_comprimento_6_composto_divisivel_por_2_e_3():
    assert prime_length('orange') is False


def test_r1_comprimento_9_composto_divisivel_por_3():
    # 9 % 2 != 0, 9 % 3 == 0 -> False
    assert prime_length('a' * 9) is False


def test_r1_comprimento_25_composto_quadrado_perfeito():
    # 25 % 5 == 0 -> False
    assert prime_length('a' * 25) is False


def test_r1_comprimento_49_composto_quadrado_perfeito_de_primo():
    # 49 % 7 == 0 -> False
    assert prime_length('a' * 49) is False


# --- Valores primos maiores ---

def test_r1_comprimento_11_primo():
    assert prime_length('a' * 11) is True


def test_r1_comprimento_13_primo():
    assert prime_length('a' * 13) is True


def test_r1_comprimento_97_primo_grande():
    assert prime_length('a' * 97) is True


def test_r1_comprimento_100_composto_grande():
    assert prime_length('a' * 100) is False


# --- Valores-limite ao redor de primos e compostos pequenos ---

@pytest.mark.parametrize("comprimento, esperado", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, False),
    (7, True),
    (8, False),
    (9, False),
    (10, False),
    (11, True),
    (12, False),
    (13, True),
])
def test_r1_tabela_comprimentos_pequenos(comprimento, esperado):
    assert prime_length('x' * comprimento) is esperado


# --- Tipo de retorno ---

def test_r1_retorno_e_booleano_para_primo():
    assert type(prime_length('abc')) is bool


def test_r1_retorno_e_booleano_para_nao_primo():
    assert type(prime_length('abcd')) is bool


# --- Entradas com caracteres especiais e espaços (comprimento conta todos os caracteres) ---

def test_r1_string_com_espacos_conta_espacos_como_caracteres():
    # 'a b c' tem comprimento 5 (primo)
    assert prime_length('a b c') is True


def test_r1_string_unicode_conta_caracteres_nao_bytes():
    # 'çãõéí' tem 5 caracteres -> primo
    assert prime_length('çãõéí') is True


def test_r1_string_com_newline_conta_newline():
    # 'ab\ncd' tem comprimento 5 (primo)
    assert prime_length('ab\ncd') is True
