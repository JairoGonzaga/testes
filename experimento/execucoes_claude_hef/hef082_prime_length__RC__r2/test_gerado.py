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

def test_r1_comprimento_0_string_vazia_retorna_false():
    assert prime_length('') is False


# --- Caminho l == 1 (limite inferior do if) ---

def test_r1_comprimento_1_retorna_false():
    assert prime_length('a') is False


def test_r1_comprimento_2_limite_inferior_do_laco_retorna_true():
    # Menor primo: o laço range(2, 2) é vazio e retorna True
    assert prime_length('ab') is True


# --- Primos pequenos (laço sem divisor encontrado) ---

@pytest.mark.parametrize("comprimento", [2, 3, 5, 7, 11, 13])
def test_r1_comprimentos_primos_retornam_true(comprimento):
    assert prime_length('x' * comprimento) is True


# --- Compostos (laço encontra divisor e retorna False) ---

@pytest.mark.parametrize("comprimento", [4, 6, 8, 9, 10, 12, 15])
def test_r1_comprimentos_compostos_retornam_false(comprimento):
    assert prime_length('x' * comprimento) is False


# --- Valores-limite ao redor de quadrados perfeitos (divisor == raiz) ---

def test_r1_comprimento_4_quadrado_perfeito_divisor_2_retorna_false():
    assert prime_length('abcd') is False


def test_r1_comprimento_9_quadrado_perfeito_divisor_3_retorna_false():
    assert prime_length('x' * 9) is False


def test_r1_comprimento_25_quadrado_perfeito_divisor_5_retorna_false():
    assert prime_length('x' * 25) is False


def test_r1_comprimento_49_quadrado_perfeito_divisor_7_retorna_false():
    assert prime_length('x' * 49) is False


# --- Limite do laço: primo grande e composto grande ---

def test_r1_comprimento_97_primo_grande_retorna_true():
    assert prime_length('x' * 97) is True


def test_r1_comprimento_100_composto_grande_retorna_false():
    assert prime_length('x' * 100) is False


# --- Conteúdo da string não influencia o resultado (apenas o comprimento) ---

def test_r1_conteudo_nao_afeta_resultado_mesmo_comprimento_primo():
    assert prime_length('   ') is True  # comprimento 3


def test_r1_conteudo_com_caracteres_unicode_usa_comprimento_em_caracteres():
    # 'çãõéí' tem 5 caracteres (primo)
    assert prime_length('çãõéí') is True


