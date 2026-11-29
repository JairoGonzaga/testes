import pytest
from alvo import iscube


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_retorna_true():
    assert iscube(1) is True


def test_r1_docstring_exemplo_2_retorna_false():
    assert iscube(2) is False


def test_r1_docstring_exemplo_menos_1_retorna_true():
    assert iscube(-1) is True


def test_r1_docstring_exemplo_64_retorna_true():
    assert iscube(64) is True


def test_r1_docstring_exemplo_zero_retorna_true():
    assert iscube(0) is True


def test_r1_docstring_exemplo_180_retorna_false():
    assert iscube(180) is False


# ---------------------------------------------------------------------------
# R1 — Cubos perfeitos positivos (ramo "a é cubo" com raiz positiva)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 100, 1000])
def test_r1_cubos_perfeitos_positivos_retornam_true(n):
    assert iscube(n ** 3) is True


# ---------------------------------------------------------------------------
# R1 — Cubos perfeitos negativos (ramo abs(a) torna a entrada positiva)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 100])
def test_r1_cubos_perfeitos_negativos_retornam_true(n):
    assert iscube(-(n ** 3)) is True


# ---------------------------------------------------------------------------
# R1 — Não cubos positivos (valores vizinhos aos cubos)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a", [
    2, 3, 4, 5, 6, 7, 9, 10, 26, 28, 65, 126, 180, 999, 1001,
])
def test_r1_nao_cubos_positivos_retornam_false(a):
    assert iscube(a) is False


# ---------------------------------------------------------------------------
# R1 — Não cubos negativos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a", [-2, -3, -4, -9, -63, -65, -180, -999])
def test_r1_nao_cubos_negativos_retornam_false(a):
    assert iscube(a) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite em torno de 0 e 1 (ramos de abs e de arredondamento)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_e_cubo():
    assert iscube(0) is True


def test_r1_limite_um_positivo_e_cubo():
    assert iscube(1) is True


def test_r1_limite_menos_um_negativo_e_cubo():
    assert iscube(-1) is True


def test_r1_limite_dois_positivo_nao_e_cubo():
    assert iscube(2) is False


def test_r1_limite_menos_dois_negativo_nao_e_cubo():
    assert iscube(-2) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite nos arredondamentos entre cubos consecutivos
# (raiz cúbica próxima de n+0.5 não deve ser confundida com cubo)
# ---------------------------------------------------------------------------

def test_r1_entre_cubos_consecutivos_7_e_8_nao_e_cubo():
    # 7 está entre 1**3 e 2**3; a raiz cúbica não é inteira
    assert iscube(7) is False


def test_r1_logo_abaixo_de_8_nao_e_cubo():
    assert iscube(8 - 1) is False


def test_r1_logo_acima_de_8_nao_e_cubo():
    assert iscube(8 + 1) is False


def test_r1_logo_abaixo_de_27_nao_e_cubo():
    assert iscube(27 - 1) is False


def test_r1_logo_acima_de_27_nao_e_cubo():
    assert iscube(27 + 1) is False


def test_r1_logo_abaixo_de_negativo_8_nao_e_cubo():
    assert iscube(-8 - 1) is False


def test_r1_logo_acima_de_negativo_8_nao_e_cubo():
    assert iscube(-8 + 1) is False


# ---------------------------------------------------------------------------
# R1 — Grandes cubos (comportamento com inteiros grandes)
# ---------------------------------------------------------------------------

def test_r1_cubo_grande_positivo_retorna_true():
    assert iscube(1000 ** 3) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(1000 ** 3)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(1000 ** 3 + 1) is False


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno (bool estrito, sem truthy)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a", [0, 1, -1, 8, 2, 180])
def test_r1_retorno_e_bool(a):
    assert isinstance(iscube(a), bool)
