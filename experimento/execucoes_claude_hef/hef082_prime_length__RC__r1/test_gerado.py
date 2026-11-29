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


# --- Caminho: l == 0 (string vazia) -> False ---

def test_r1_comprimento_zero_retorna_false():
    assert prime_length('') is False


# --- Caminho: l == 1 -> False (limite do if l == 0 or l == 1) ---

def test_r1_comprimento_um_retorna_false():
    assert prime_length('a') is False


# --- Limites ao redor de 1 e 2 ---

def test_r1_comprimento_dois_menor_primo_retorna_true():
    # l = 2: laço range(2, 2) é vazio -> True
    assert prime_length('ab') is True


def test_r1_comprimento_tres_primo_retorna_true():
    # l = 3: laço range(2, 3) testa só i=2, 3 % 2 != 0 -> True
    assert prime_length('abc') is True


def test_r1_comprimento_quatro_composto_retorna_false():
    # l = 4: i=2 divide 4 -> False
    assert prime_length('abcd') is False


# --- Caminho: divisor encontrado no laço (retorno False dentro do for) ---

def test_r1_comprimento_seis_divisivel_por_dois_retorna_false():
    assert prime_length('orange') is False


def test_r1_comprimento_nove_divisivel_por_tres_retorna_false():
    # 9 % 2 != 0, mas 9 % 3 == 0 -> False
    assert prime_length('a' * 9) is False


def test_r1_comprimento_quadrado_perfeito_25_retorna_false():
    # 25 % 5 == 0 -> False (divisor no limite de sqrt, mas o código testa até l-1)
    assert prime_length('a' * 25) is False


# --- Caminho: laço completo sem divisor -> True ---

def test_r1_comprimento_onze_primo_retorna_true():
    assert prime_length('a' * 11) is True


def test_r1_comprimento_treze_primo_retorna_true():
    assert prime_length('a' * 13) is True


def test_r1_comprimento_primo_grande_retorna_true():
    # 101 é primo; laço percorre todos os i de 2 a 100
    assert prime_length('a' * 101) is True


def test_r1_comprimento_grande_composto_retorna_false():
    # 100 é divisível por 2 -> False logo no início do laço
    assert prime_length('a' * 100) is False


# --- Entradas de tipos/valores fora do texto da especificação ---
# O código usa apenas len(string); qualquer objeto com len() é aceito.

def test_r1_lista_de_comprimento_primo_retorna_true():
    assert prime_length([1, 2, 3]) is True


def test_r1_lista_vazia_retorna_false():
    assert prime_length([]) is False


def test_r1_string_com_espacos_conta_como_caracteres():
    # 'a b' tem comprimento 3 (primo) -> True
    assert prime_length('a b') is True


def test_r1_string_unicode_conta_codepoints():
    # 'ção' tem 3 codepoints -> primo -> True
    assert prime_length('ção') is True
