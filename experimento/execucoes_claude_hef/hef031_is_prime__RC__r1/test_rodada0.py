import pytest

from alvo import is_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se n é primo, False caso contrário (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_6_nao_primo():
    assert is_prime(6) is False


def test_r1_docstring_exemplo_101_primo():
    assert is_prime(101) is True


def test_r1_docstring_exemplo_11_primo():
    assert is_prime(11) is True


def test_r1_docstring_exemplo_13441_primo():
    assert is_prime(13441) is True


def test_r1_docstring_exemplo_61_primo():
    assert is_prime(61) is True


def test_r1_docstring_exemplo_4_nao_primo():
    assert is_prime(4) is False


def test_r1_docstring_exemplo_1_nao_primo():
    assert is_prime(1) is False


# ---------------------------------------------------------------------------
# Caminho: if n < 2 -> return False (valores-limite e inválidos)
# ---------------------------------------------------------------------------

def test_r1_caminho_n_menor_que_2_zero_nao_primo():
    assert is_prime(0) is False


def test_r1_caminho_n_menor_que_2_negativo_nao_primo():
    assert is_prime(-1) is False


def test_r1_caminho_n_menor_que_2_negativo_grande_nao_primo():
    assert is_prime(-7) is False


def test_r1_limite_n_igual_1_nao_primo():
    assert is_prime(1) is False


def test_r1_limite_n_igual_2_primo():
    # Fronteira inferior: n == 2 passa do 'if n < 2' e cai no laço vazio (range(2, 1))
    assert is_prime(2) is True


def test_r1_limite_n_igual_3_primo():
    # range(2, 2) é vazio: nenhum divisor testado, retorna True
    assert is_prime(3) is True


# ---------------------------------------------------------------------------
# Caminho: laço for k in range(2, n - 1) -> divisor encontrado -> return False
# ---------------------------------------------------------------------------

def test_r1_laco_divisor_encontrado_4_nao_primo():
    # 4 % 2 == 0 -> False
    assert is_prime(4) is False


def test_r1_laco_divisor_encontrado_9_nao_primo():
    # 9 % 3 == 0 -> False
    assert is_prime(9) is False


def test_r1_laco_divisor_encontrado_6_nao_primo():
    assert is_prime(6) is False


def test_r1_laco_divisor_encontrado_25_nao_primo():
    assert is_prime(25) is False


def test_r1_laco_divisor_encontrado_1001_nao_primo():
    # 1001 = 7 * 11 * 13
    assert is_prime(1001) is False


def test_r1_laco_divisor_encontrado_quadrado_de_primo_nao_primo():
    # 49 = 7 * 7
    assert is_prime(49) is False


# ---------------------------------------------------------------------------
# Caminho: laço percorre tudo sem divisor -> return True
# ---------------------------------------------------------------------------

def test_r1_laco_sem_divisor_5_primo():
    assert is_prime(5) is True


def test_r1_laco_sem_divisor_7_primo():
    assert is_prime(7) is True


def test_r1_laco_sem_divisor_97_primo():
    assert is_prime(97) is True


def test_r1_laco_sem_divisor_7919_primo():
    assert is_prime(7919) is True


# ---------------------------------------------------------------------------
# Limites do laço: n - 1 exclusivo; divisores próximos de n
# ---------------------------------------------------------------------------

def test_r1_limite_laco_n_menos_1_nao_testado_2_primo():
    # range(2, 2) vazio para n == 3 (k == n-1 nunca é testado)
    assert is_prime(2) is True


def test_r1_limite_laco_divisor_n_menos_1_nao_primo_4():
    # Para n == 4, range(2, 3) testa k == 2 (n - 2), não k == n - 1
    assert is_prime(4) is False


def test_r1_limite_laco_divisor_proximo_de_n_primo_grande():
    # Todos os k em range(2, n-1) são testados; primo grande sem divisor
    assert is_prime(104729) is True


# ---------------------------------------------------------------------------
# Tipos de retorno: sempre booleano
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 6, 9, 11, 61, 101, 13441])
def test_r1_retorno_e_booleano(n):
    assert isinstance(is_prime(n), bool)


# ---------------------------------------------------------------------------
# Parametrizado: conjunto de primos e não-primos pequenos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37])
def test_r1_primos_pequenos(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [0, 1, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20])
def test_r1_nao_primos_pequenos(n):
    assert is_prime(n) is False
