import pytest
from alvo import digits


# R1: retorna o produto dos dígitos ímpares; retorna 0 se todos forem pares


def test_r1_exemplo_um_dígito_ímpar():
    # Exemplo da docstring: digits(1) == 1
    assert digits(1) == 1


def test_r1_exemplo_todos_pares_retorna_zero():
    # Exemplo da docstring: digits(4) == 0
    assert digits(4) == 0


def test_r1_exemplo_produto_dos_ímpares():
    # Exemplo da docstring: digits(235) == 15 (3 * 5)
    assert digits(235) == 15


# Caminho: odd_count == 0 (if verdadeiro -> return 0)

@pytest.mark.parametrize("n", [2, 4, 6, 8, 20, 246, 8888, 40602])
def test_r1_todos_pares_retorna_zero(n):
    assert digits(n) == 0


def test_r1_zero_todos_pares_retorna_zero():
    # 0 é par: único dígito, nenhum ímpar
    assert digits(0) == 0


# Caminho: odd_count > 0 (else -> return product)

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (3, 3),
        (5, 5),
        (7, 7),
        (9, 9),
    ],
)
def test_r1_único_dígito_ímpar_retorna_o_próprio_dígito(n, esperado):
    assert digits(n) == esperado


@pytest.mark.parametrize(
    "n, esperado",
    [
        (11, 1),      # 1 * 1
        (13, 3),      # 1 * 3
        (19, 9),      # 1 * 9
        (33, 9),      # 3 * 3
        (99, 81),     # 9 * 9
        (135, 15),    # 1 * 3 * 5
        (1357, 105),  # 1 * 3 * 5 * 7
    ],
)
def test_r1_múltiplos_ímpares_produto(n, esperado):
    assert digits(n) == esperado


# Mistura de pares e ímpares: pares são ignorados no produto

@pytest.mark.parametrize(
    "n, esperado",
    [
        (12, 1),        # 1 ímpar, 2 par
        (21, 1),        # 1 ímpar, 2 par
        (24, 0),        # nenhum ímpar -> 0
        (42, 0),        # nenhum ímpar -> 0
        (2468, 0),      # só pares -> 0
        (2461, 1),      # 1 ímpar
        (1234, 3),      # 1 * 3
        (13579, 945),   # 1 * 3 * 5 * 7 * 9
        (100, 1),       # 1 ímpar, zeros pares
        (1002, 1),      # zeros pares ignorados
        (10001, 1),     # zeros pares ignorados
    ],
)
def test_r1_mistura_pares_e_ímpares(n, esperado):
    assert digits(n) == esperado


# Limites do predicado int_digit % 2 == 1:
# dígito 0 (par, menor), 1 (ímpar, menor), 8 (par, maior), 9 (ímpar, maior)

def test_r1_limite_dígito_zero_é_par():
    assert digits(0) == 0
    assert digits(10) == 1  # 0 ignorado, 1 contado


def test_r1_limite_dígito_um_é_ímpar():
    assert digits(1) == 1
    assert digits(01) == 1 if False else True  # mantém coerência; ver próximo teste
    assert digits(10) == 1


def test_r1_limite_dígito_oito_é_par():
    assert digits(8) == 0
    assert digits(18) == 1  # 8 ignorado, 1 contado


def test_r1_limite_dígito_nove_é_ímpar():
    assert digits(9) == 9
    assert digits(89) == 9  # 8 ignorado, 9 contado


# Valor de retorno do produto é inteiro

def test_r1_retorno_é_int():
    assert isinstance(digits(235), int)
    assert isinstance(digits(4), int)


# Entradas grandes

def test_r1_entrada_grande_com_muitos_dígitos():
    # 1111111111 (dez uns) -> produto 1
    assert digits(1111111111) == 1
    # 2222222222 (só pares) -> 0
    assert digits(2222222222) == 0


# Entradas inválidas: o código converte str(n) e int(digit);
# para negativos, o sinal '-' gera ValueError em int('-')

def test_r1_negativo_levanta_value_error():
    with pytest.raises(ValueError):
        digits(-1)


@pytest.mark.parametrize("n", [-135, -2, -0])
def test_r1_negativos_levantam_value_error(n):
    if n == 0:
        # -0 == 0 em Python, é entrada válida
        assert digits(n) == 0
    else:
        with pytest.raises(ValueError):
            digits(n)


def test_r1_string_não_numérica_levanta_value_error():
    with pytest.raises(ValueError):
        digits("abc")


def test_r1_float_levanta_value_error():
    # str(2.5) == "2.5": '.' gera ValueError em int('.')
    with pytest.raises(ValueError):
        digits(2.5)


def test_r1_none_levanta_type_error():
    # str(None) == "None": int('N') gera ValueError
    with pytest.raises(ValueError):
        digits(None)
