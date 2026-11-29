import pytest
from alvo import iscube


# ---------------------------------------------------------------------------
# R1 - exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_um_e_cubo():
    assert iscube(1) is True


def test_r1_exemplo_dois_nao_e_cubo():
    assert iscube(2) is False


def test_r1_exemplo_menos_um_e_cubo():
    assert iscube(-1) is True


def test_r1_exemplo_64_e_cubo():
    assert iscube(64) is True


def test_r1_exemplo_zero_e_cubo():
    assert iscube(0) is True


def test_r1_exemplo_180_nao_e_cubo():
    assert iscube(180) is False


# ---------------------------------------------------------------------------
# R1 - caminho: a = abs(a) (valores negativos e positivos simétricos)
# ---------------------------------------------------------------------------

def test_r1_negativo_de_cubo_perfeito_e_cubo():
    assert iscube(-8) is True


def test_r1_negativo_de_cubo_perfeito_grande_e_cubo():
    assert iscube(-1000) is True


def test_r1_negativo_nao_cubo_perfeito_retorna_false():
    assert iscube(-2) is False


def test_r1_negativo_de_180_retorna_false():
    assert iscube(-180) is False


def test_r1_simetria_positivo_negativo_mesmo_resultado():
    for n in [0, 1, 2, 7, 8, 27, 28, 64, 180, 1000]:
        assert iscube(n) == iscube(-n)


# ---------------------------------------------------------------------------
# R1 - caminho: round(a ** (1/3)) e elevação ao cubo (cubos perfeitos)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000])
def test_r1_cubos_perfeitos_positivos_retornam_true(n):
    assert iscube(n) is True


@pytest.mark.parametrize("n", [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000])
def test_r1_cubos_perfeitos_negativos_retornam_true(n):
    assert iscube(-n) is True


def test_r1_cubo_de_dois_retorna_true():
    assert iscube(8) is True


def test_r1_cubo_de_dez_retorna_true():
    assert iscube(1000) is True


# ---------------------------------------------------------------------------
# R1 - valores-limite ao redor de cubos perfeitos (lado inferior e superior)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 2, 7, 9, 26, 28, 63, 65, 124, 126, 179, 181])
def test_r1_vizinhos_de_cubos_retornam_false(n):
    assert iscube(n) is False


@pytest.mark.parametrize("n", [-2, -7, -9, -26, -28, -63, -65, -124, -126, -179, -181])
def test_r1_vizinhos_negativos_de_cubos_retornam_false(n):
    assert iscube(n) is False


def test_r1_limite_inferior_do_primeiro_cubo_positivo():
    # 0 e 1 são cubos; 2 não é
    assert iscube(0) is True
    assert iscube(1) is True
    assert iscube(2) is False


def test_r1_limite_superior_entre_cubos_consecutivos():
    # 7 < 8 (cubo de 2): não é cubo; 8 é cubo
    assert iscube(7) is False
    assert iscube(8) is True
    assert iscube(9) is False


def test_r1_limite_entre_27_e_64():
    assert iscube(26) is False
    assert iscube(27) is True
    assert iscube(28) is False
    assert iscube(63) is False
    assert iscube(64) is True
    assert iscube(65) is False


# ---------------------------------------------------------------------------
# R1 - retorno é booleano (tipo do resultado)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_bool_para_cubo():
    assert type(iscube(27)) is bool


def test_r1_retorno_e_bool_para_nao_cubo():
    assert type(iscube(10)) is bool


# ---------------------------------------------------------------------------
# R1 - entradas grandes (comportamento atual com float)
# ---------------------------------------------------------------------------

def test_r1_cubo_grande_retorna_true():
    assert iscube(10 ** 6) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(10 ** 6)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(10 ** 6 + 1) is False
