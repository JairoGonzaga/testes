import pytest
from alvo import iscube


# R1 — iscube(a) retorna True se a é cubo de algum inteiro, False caso contrário.
# Implementação de referência: a = abs(a); int(round(a ** (1/3))) ** 3 == a


# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_um_e_cubo_perfeito():
    assert iscube(1) is True


def test_r1_exemplo_dois_nao_e_cubo():
    assert iscube(2) is False


def test_r1_exemplo_menos_um_e_cubo_negativo():
    assert iscube(-1) is True


def test_r1_exemplo_sessenta_e_quatro_e_cubo():
    assert iscube(64) is True


def test_r1_exemplo_zero_e_cubo():
    assert iscube(0) is True


def test_r1_exemplo_cento_e_oitenta_nao_e_cubo():
    assert iscube(180) is False


# --- Cubos positivos e negativos (R1, caminho de retorno True) ---

@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100, 1000, 12, 21])
def test_r1_cubos_positivos_retornam_true(n):
    assert iscube(n ** 3) is True


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100, 1000, 12, 21])
def test_r1_cubos_negativos_retornam_true(n):
    assert iscube(-(n ** 3)) is True


# --- Valores-limite ao redor de cubos (R1, caminho de retorno False) ---

@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_abaixo_do_cubo_retorna_false(n):
    assert iscube(n ** 3 - 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_acima_do_cubo_retorna_false(n):
    assert iscube(n ** 3 + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_abaixo_do_cubo_negativo_retorna_false(n):
    assert iscube(-(n ** 3) + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 100])
def test_r1_um_acima_do_cubo_negativo_retorna_false(n):
    assert iscube(-(n ** 3) - 1) is False


# --- Valores-limite em torno de 0 e 1 (R1) ---

def test_r1_zero_retorna_true():
    assert iscube(0) is True


def test_r1_um_retorna_true():
    assert iscube(1) is True


def test_r1_menos_um_retorna_true():
    assert iscube(-1) is True


def test_r1_dois_retorna_false():
    assert iscube(2) is False


def test_r1_menos_dois_retorna_false():
    assert iscube(-2) is False


# --- Uso de abs(): simetria entre positivo e negativo (R1) ---

@pytest.mark.parametrize("a", [0, 1, 2, 3, 8, 27, 64, 180, 1000, 999999])
def test_r1_simetria_sinal_com_abs(a):
    assert iscube(a) == iscube(-a)


# --- Arredondamento da raiz cúbica em casos próximos a inteiros (R1) ---

@pytest.mark.parametrize("n", [999, 1000, 1001, 9999, 10000, 10001])
def test_r1_fronteiras_de_potencias_de_dez(n):
    expected = any(k ** 3 == abs(n) for k in range(0, 23))
    assert iscube(n) is expected


def test_r1_cubo_grande_retorna_true():
    assert iscube(10 ** 15) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(10 ** 15)) is True


def test_r1_inteiro_grande_nao_cubo_retorna_false():
    assert iscube(10 ** 15 + 1) is False


# --- Tipo de retorno (R1) ---

@pytest.mark.parametrize("a", [0, 1, 2, 8, -8, 180])
def test_r1_retorno_e_booleano(a):
    assert isinstance(iscube(a), bool)
