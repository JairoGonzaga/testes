import pytest

from alvo import is_prime


# R1 — is_prime retorna True para primos e False para não primos (docstring).

# --- Exemplos da docstring (R1) ---

def test_r1_docstring_composto_6_retorna_false():
    assert is_prime(6) is False


def test_r1_docstring_primo_101_retorna_true():
    assert is_prime(101) is True


def test_r1_docstring_primo_11_retorna_true():
    assert is_prime(11) is True


def test_r1_docstring_grande_composto_13441_retorna_true():
    # Valor fixado conforme o comportamento atual da docstring/código.
    assert is_prime(13441) is True


def test_r1_docstring_primo_61_retorna_true():
    assert is_prime(61) is True


def test_r1_docstring_composto_4_retorna_false():
    assert is_prime(4) is False


def test_r1_docstring_1_retorna_false():
    assert is_prime(1) is False


# --- Caminho n < 2 (ramo do if inicial) e valores-limite ---

@pytest.mark.parametrize("n", [0, 1, -1, -7, -100])
def test_r1_menor_que_2_retorna_false(n):
    assert is_prime(n) is False


def test_r1_limite_n_igual_a_1_retorna_false():
    assert is_prime(1) is False


def test_r1_limite_n_igual_a_2_retorna_true():
    # Lado de cima do limite n < 2: 2 não é menor que 2, segue o laço.
    # range(2, 1) é vazio, portanto retorna True.
    assert is_prime(2) is True


# --- Primos pequenos (laço sem encontrar divisor) ---

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
def test_r1_primos_pequenos_retornam_true(n):
    assert is_prime(n) is True


# --- Compostos pequenos (laço encontra divisor e retorna False) ---

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 25, 27])
def test_r1_compostos_pequenos_retornam_false(n):
    assert is_prime(n) is False


# --- Limite do range(2, n - 1): o último divisor testado é n - 2 ---

def test_r1_limite_n_igual_a_3_range_vazio_retorna_true():
    # range(2, 2) é vazio -> True
    assert is_prime(3) is True


def test_r1_limite_n_igual_a_4_detecta_divisor_2():
    # range(2, 3) = [2]; 4 % 2 == 0 -> False
    assert is_prime(4) is False


def test_r1_limite_quadrado_de_primo_9_detecta_divisor_3():
    # range(2, 8) inclui 3; 9 % 3 == 0 -> False
    assert is_prime(9) is False


def test_r1_composto_com_divisor_no_fim_do_range():
    # 2 * 47 = 94; divisor 2 é encontrado logo no início.
    assert is_prime(94) is False


def test_r1_quadrado_de_primo_grande_composto():
    # 97 * 97 = 9409; divisor 97 está dentro de range(2, 9408).
    assert is_prime(9409) is False


def test_r1_primo_maior_que_quadrado_de_menor_primo_testado():
    # 97 é primo; verifica que o laço não encontra falso divisor.
    assert is_prime(97) is True


# --- Ramo de retorno final True após o laço ---

def test_r1_primo_grande_percorre_todo_o_laco_e_retorna_true():
    # 7919 é primo (1000º primo); percorre o laço inteiro sem divisor.
    assert is_prime(7919) is True


def test_r1_primo_de_mersenne_pequeno_retorna_true():
    # 2**13 - 1 = 8191 é primo.
    assert is_prime(8191) is True


# --- Tipo de retorno ---

@pytest.mark.parametrize("n", [2, 4, 97, 100])
def test_r1_retorno_e_booleano(n):
    assert isinstance(is_prime(n), bool)


# --- Entradas inválidas: comportamento atual não trata tipos ---

def test_r1_zero_retorna_false_pelo_ramo_n_menor_que_2():
    assert is_prime(0) is False


def test_r1_negativo_retorna_false_pelo_ramo_n_menor_que_2():
    assert is_prime(-5) is False


def test_r1_float_inteiro_2_0_com_range_levanta_typeerror():
    # range() não aceita float; comportamento atual é levantar TypeError.
    with pytest.raises(TypeError):
        is_prime(2.0)


def test_r1_float_nao_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        is_prime(7.5)


def test_r1_none_levanta_typeerror():
    # None < 2 levanta TypeError em Python 3.
    with pytest.raises(TypeError):
        is_prime(None)


def test_r1_string_levanta_typeerror():
    with pytest.raises(TypeError):
        is_prime("7")
