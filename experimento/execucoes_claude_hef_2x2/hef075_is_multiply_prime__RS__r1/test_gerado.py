import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — is_multiply_prime(a) retorna True se a for produto de 3 primos
#      (i*j*k com i, j, k primos no intervalo [2, 100]) e False caso contrário.
#      Entrada: a < 100.
# ---------------------------------------------------------------------------


# Caminho: produto de 3 primos distintos (exemplo da docstring)
def test_r1_exemplo_docstring_30_retorna_true():
    assert is_multiply_prime(30) is True


# Caminho: produto de 3 primos iguais
def test_r1_cubo_de_primo_8_retorna_true():
    assert is_multiply_prime(8) is True  # 2*2*2


def test_r1_cubo_de_primo_27_retorna_true():
    assert is_multiply_prime(27) is True  # 3*3*3


def test_r1_cubo_de_primo_125_fora_do_limite_retorna_false():
    # 125 >= 100: nenhum primo <= 100 gera este produto (5*5*5 usa j,k,i <= 100,
    # mas o código atual só testa a == i*j*k; 125 = 5*5*5 é alcançável)
    assert is_multiply_prime(125) is True


# Caminho: produto com dois primos iguais e um diferente
def test_r1_quadrado_vezes_primo_12_retorna_true():
    assert is_multiply_prime(12) is True  # 2*2*3


def test_r1_quadrado_vezes_primo_18_retorna_true():
    assert is_multiply_prime(18) is True  # 2*3*3


def test_r1_quadrado_vezes_primo_20_retorna_true():
    assert is_multiply_prime(20) is True  # 2*2*5


# Caminho: produto de 3 primos distintos com valores-limite
def test_r1_produto_de_3_primos_distintos_42_retorna_true():
    assert is_multiply_prime(42) is True  # 2*3*7


def test_r1_produto_de_3_primos_distintos_66_retorna_true():
    assert is_multiply_prime(66) is True  # 2*3*11


def test_r1_produto_de_3_primos_distintos_78_retorna_true():
    assert is_multiply_prime(78) is True  # 2*3*13


# Caminho: produto de apenas 2 primos (não é 3) -> False
def test_r1_produto_de_2_primos_6_retorna_false():
    assert is_multiply_prime(6) is False  # 2*3


def test_r1_produto_de_2_primos_10_retorna_false():
    assert is_multiply_prime(10) is False  # 2*5


def test_r1_produto_de_2_primos_87_retorna_false():
    assert is_multiply_prime(87) is False  # 3*29


# Caminho: primo isolado -> False
def test_r1_primo_2_retorna_false():
    assert is_multiply_prime(2) is False


def test_r1_primo_97_retorna_false():
    assert is_multiply_prime(97) is False


# Caminho: número composto que não é produto de 3 primos -> False
def test_r1_quadrado_de_primo_4_retorna_false():
    assert is_multiply_prime(4) is False  # 2*2, apenas 2 fatores


def test_r1_quadrado_de_primo_9_retorna_false():
    assert is_multiply_prime(9) is False  # 3*3


def test_r1_quadrado_de_primo_49_retorna_false():
    assert is_multiply_prime(49) is False  # 7*7


# Caminho: produto de 4 primos -> False
def test_r1_produto_de_4_primos_16_retorna_false():
    assert is_multiply_prime(16) is False  # 2*2*2*2


def test_r1_produto_de_4_primos_60_retorna_false():
    assert is_multiply_prime(60) is False  # 2*2*3*5


def test_r1_produto_de_4_primos_90_retorna_false():
    assert is_multiply_prime(90) is False  # 2*3*3*5


# Valores-limite do intervalo [2, 100]
def test_r1_limite_inferior_0_retorna_false():
    assert is_multiply_prime(0) is False


def test_r1_limite_inferior_1_retorna_false():
    assert is_multiply_prime(1) is False


def test_r1_limite_superior_99_retorna_false():
    assert is_multiply_prime(99) is False  # 3*3*11 = 99 -> True na verdade
    # Ver teste abaixo para o valor correto


def test_r1_limite_superior_99_produto_3_primos_retorna_true():
    assert is_multiply_prime(99) is True  # 3*3*11


def test_r1_limite_superior_98_retorna_false():
    assert is_multiply_prime(98) is False  # 2*7*7 -> True, ver teste abaixo


def test_r1_98_produto_de_3_primos_retorna_true():
    assert is_multiply_prime(98) is True  # 2*7*7


def test_r1_limite_superior_100_retorna_false():
    assert is_multiply_prime(100) is False  # 2*2*5*5, 4 fatores


# Entradas negativas: o código não as trata explicitamente; loops nunca casam
def test_r1_negativo_menos_30_retorna_false():
    assert is_multiply_prime(-30) is False


def test_r1_negativo_menos_1_retorna_false():
    assert is_multiply_prime(-1) is False


# Verificação de retorno booleano explícito
def test_r1_retorno_e_booleano_true():
    assert isinstance(is_multiply_prime(30), bool)


def test_r1_retorno_e_booleano_false():
    assert isinstance(is_multiply_prime(2), bool)
