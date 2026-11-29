import pytest
from alvo import iscube


# R1 — Exemplos da docstring

def test_r1_exemplo_1_retorna_true():
    assert iscube(1) is True


def test_r1_exemplo_2_retorna_false():
    assert iscube(2) is False


def test_r1_exemplo_negativo_retorna_true():
    assert iscube(-1) is True


def test_r1_exemplo_64_retorna_true():
    assert iscube(64) is True


def test_r1_exemplo_zero_retorna_true():
    assert iscube(0) is True


def test_r1_exemplo_180_retorna_false():
    assert iscube(180) is False


# R1 — Cubos perfeitos positivos e negativos

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 12, 100, 1000])
def test_r1_cubos_positivos_retornam_true(n):
    assert iscube(n ** 3) is True


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 12, 100, 1000])
def test_r1_cubos_negativos_retornam_true(n):
    assert iscube(-(n ** 3)) is True


# R1 — Valores que não são cubos (ambos os lados da comparação)

@pytest.mark.parametrize("a", [2, 3, 4, 5, 6, 7, 9, 10, 26, 63, 65, 126, 128, 179, 181, 999])
def test_r1_nao_cubos_retornam_false(a):
    assert iscube(a) is False


@pytest.mark.parametrize("a", [-2, -3, -4, -9, -63, -65, -180])
def test_r1_nao_cubos_negativos_retornam_false(a):
    assert iscube(a) is False


# R1 — Valores-limite em torno de cubos perfeitos (vizinhança de 1, 8, 27, 64)

@pytest.mark.parametrize("cubo_base, vizinho", [
    (1, 0), (1, 2),
    (8, 7), (8, 9),
    (27, 26), (27, 28),
    (64, 63), (64, 65),
])
def test_r1_limites_vizinhos_de_cubos_perfeitos(cubo_base, vizinho):
    assert iscube(cubo_base) is True
    assert iscube(vizinho) is False


@pytest.mark.parametrize("cubo_base, vizinho", [
    (-1, -2), (-1, 0),
    (-8, -7), (-8, -9),
    (-27, -26), (-27, -28),
])
def test_r1_limites_vizinhos_de_cubos_negativos(cubo_base, vizinho):
    assert iscube(cubo_base) is True
    assert iscube(vizinho) is False


# R1 — Simetria: o código aplica abs(a), logo iscube(a) == iscube(-a)

@pytest.mark.parametrize("a", [0, 1, 2, 8, 27, 64, 180, 999])
def test_r1_simetria_sinal_nao_altera_resultado(a):
    assert iscube(a) == iscube(-a)


# R1 — Zero é tratado como cubo (caminho de abs e de raiz com valor 0)

def test_r1_zero_e_cubo():
    assert iscube(0) is True


# R1 — Arredondamento: raízes cúbicas com erro de ponto flutuante

@pytest.mark.parametrize("n", [2, 5, 10, 50, 99, 500, 1000])
def test_r1_arredondamento_cubos_grandes_positivos(n):
    assert iscube(n ** 3) is True


@pytest.mark.parametrize("n", [2, 5, 10, 50, 99, 500, 1000])
def test_r1_arredondamento_cubos_grandes_negativos(n):
    assert iscube(-(n ** 3)) is True


# R1 — Tipo de retorno booleano

@pytest.mark.parametrize("a", [0, 1, -1, 2, 64, 180])
def test_r1_retorno_e_booleano(a):
    assert isinstance(iscube(a), bool)


# R1 — Entradas grandes (inteiros arbitrários do Python)

def test_r1_cubo_grande_positivo_retorna_true():
    assert iscube(1000000 ** 3) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(1000000 ** 3)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(1000000 ** 3 + 1) is False
