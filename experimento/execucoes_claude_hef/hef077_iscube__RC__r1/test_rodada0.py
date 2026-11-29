import pytest
from alvo import iscube


# R1: retorna True se o inteiro for cubo perfeito de algum inteiro, False caso contrário.

# --- Exemplos da docstring ---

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


# --- Caminho: a = abs(a) com entrada negativa (ramo de sinal) ---

def test_r1_negativo_cubo_perfeito_retorna_true():
    assert iscube(-8) is True
    assert iscube(-27) is True
    assert iscube(-1000) is True


def test_r1_negativo_nao_cubo_retorna_false():
    assert iscube(-2) is False
    assert iscube(-180) is False
    assert iscube(-9) is False


def test_r1_simetria_sinal_para_cubos_perfeitos():
    for n in range(1, 50):
        assert iscube(n ** 3) is True
        assert iscube(-(n ** 3)) is True


# --- Caminho: arredondamento de a ** (1/3) (round / int) ---

def test_r1_cubos_perfeitos_positivos_pequenos():
    for n in range(0, 30):
        assert iscube(n ** 3) is True


def test_r1_cubos_perfeitos_grandes():
    assert iscube(1000000) is True      # 100**3
    assert iscube(1000 ** 3) is True    # 1e9
    assert iscube(12345 ** 3) is True


def test_r1_quadrados_proximos_de_cubo_nao_sao_cubo():
    assert iscube(3) is False
    assert iscube(4) is False
    assert iscube(7) is False
    assert iscube(26) is False
    assert iscube(28) is False


def test_r1_valores_adjacentes_a_cubos_retornam_false():
    # Valores imediatamente acima e abaixo de cubos perfeitos
    for n in range(2, 30):
        cubo = n ** 3
        assert iscube(cubo - 1) is False
        assert iscube(cubo + 1) is False


def test_r1_valores_adjacentes_a_cubos_negativos_retornam_false():
    for n in range(2, 30):
        cubo = -(n ** 3)
        assert iscube(cubo - 1) is False
        assert iscube(cubo + 1) is False


# --- Valores-limite de magnitude ---

def test_r1_limite_um_e_zero():
    assert iscube(0) is True
    assert iscube(1) is True
    assert iscube(-1) is True


def test_r1_limite_proximo_de_dois():
    assert iscube(2) is False
    assert iscube(-2) is False


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(10 ** 9 + 1) is False
    assert iscube(10 ** 12 - 1) is False


# --- Entradas inválidas / tipos não inteiros tratados pelo código ---

def test_r1_float_cubo_perfeito_retorna_true():
    # abs(8.0) -> 8.0; int(round(8.0 ** (1/3))) ** 3 == 8.0
    assert iscube(8.0) is True


def test_r1_float_nao_cubo_retorna_false():
    assert iscube(2.0) is False


def test_r1_float_nao_inteiro_retorna_false():
    assert iscube(8.5) is False


def test_r1_bool_true_tratado_como_um():
    # True é int (1); abs(True) == 1 -> cubo
    assert iscube(True) is True


def test_r1_bool_false_tratado_como_zero():
    assert iscube(False) is True


def test_r1_entrada_nao_numerica_levanta_erro():
    # Código não valida tipo: string falha em abs()
    with pytest.raises(TypeError):
        iscube("8")


def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        iscube(None)
