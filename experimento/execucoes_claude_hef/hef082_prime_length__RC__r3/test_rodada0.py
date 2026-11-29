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


def test_r1_exemplo_orange_comprimento_6_composto():
    assert prime_length('orange') is False


# --- Caminho: l == 0 (primeiro ramo do if, borda inferior) ---

def test_r1_comprimento_0_retorna_false():
    assert prime_length('') is False


# --- Caminho: l == 1 (segundo ramo do if, valor-limite) ---

def test_r1_comprimento_1_retorna_false():
    assert prime_length('a') is False


# --- Limite logo acima do if: l == 2 (menor primo; laço range(2, 2) vazio) ---

def test_r1_comprimento_2_menor_primo_retorna_true():
    assert prime_length('ab') is True


def test_r1_comprimento_3_primo_laco_sem_divisor_retorna_true():
    assert prime_length('abc') is True


# --- Caminho: laço encontra divisor (return False dentro do for) ---

def test_r1_comprimento_4_primeiro_composto_retorna_false():
    # 4 % 2 == 0 -> retorno False dentro do laço
    assert prime_length('abcd') is False


def test_r1_comprimento_6_composto_retorna_false():
    assert prime_length('abcdef') is False


def test_r1_comprimento_9_quadrado_perfeito_retorna_false():
    # 9 % 3 == 0
    assert prime_length('a' * 9) is False


def test_r1_comprimento_15_composto_retorna_false():
    assert prime_length('a' * 15) is False


# --- Caminho: laço percorre todo o range sem divisor (return True final) ---

def test_r1_comprimento_11_primo_retorna_true():
    assert prime_length('a' * 11) is True


def test_r1_comprimento_13_primo_retorna_true():
    assert prime_length('a' * 13) is True


def test_r1_comprimento_97_primo_grande_retorna_true():
    assert prime_length('a' * 97) is True


# --- Valores-limite de composto vs. primo ao redor de 2 e 3 ---

def test_r1_comprimento_5_limite_primo_retorna_true():
    assert prime_length('a' * 5) is True


def test_r1_comprimento_25_quadrado_de_primo_retorna_false():
    assert prime_length('a' * 25) is False


# --- Tipo de retorno: sempre booleano estrito ---

@pytest.mark.parametrize("entrada", ['', 'a', 'ab', 'abcd', 'abcde', 'abcdef'])
def test_r1_retorno_e_sempre_bool(entrada):
    assert type(prime_length(entrada)) is bool


# --- Entradas inválidas: comportamento atual para não-strings ---

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        prime_length(None)


def test_r1_entrada_inteiro_levanta_type_error():
    # len(int) não é suportado pelo código atual
    with pytest.raises(TypeError):
        prime_length(7)


def test_r1_entrada_lista_com_comprimento_primo_retorna_true():
    # O código usa apenas len(); listas com comprimento primo também são aceitas
    assert prime_length([1, 2, 3]) is True


def test_r1_entrada_lista_com_comprimento_composto_retorna_false():
    assert prime_length([1, 2, 3, 4]) is False
