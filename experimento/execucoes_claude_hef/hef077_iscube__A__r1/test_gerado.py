import pytest
from alvo import iscube


# R1 — Retorna True quando o inteiro é cubo de algum inteiro (casos da docstring)

def test_r1_cubo_de_1_retorna_true():
    # 1 = 1**3
    assert iscube(1) is True


def test_r1_nao_cubo_2_retorna_false():
    # Não existe inteiro k tal que k**3 == 2
    assert iscube(2) is False


def test_r1_cubo_negativo_menos_1_retorna_true():
    # -1 = (-1)**3
    assert iscube(-1) is True


def test_r1_cubo_64_retorna_true():
    # 64 = 4**3
    assert iscube(64) is True


def test_r1_zero_retorna_true():
    # 0 = 0**3
    assert iscube(0) is True


def test_r1_nao_cubo_180_retorna_false():
    # 180 está entre 125 (5**3) e 216 (6**3), não é cubo perfeito
    assert iscube(180) is False


# R1 — Valores-limite em torno de cubos perfeitos

def test_r1_cubo_perfeito_positivo_27_retorna_true():
    # 27 = 3**3
    assert iscube(27) is True


def test_r1_quadrado_perfeito_nao_e_cubo_4_retorna_false():
    # 4 é quadrado perfeito, mas não é cubo
    assert iscube(4) is False


def test_r1_cubo_perfeito_negativo_menos_27_retorna_true():
    # -27 = (-3)**3
    assert iscube(-27) is True


def test_r1_quase_cubo_uma_unidade_acima_retorna_false():
    # 28 = 27 + 1, não é cubo
    assert iscube(28) is False


def test_r1_quase_cubo_uma_unidade_abaixo_retorna_false():
    # 26 = 27 - 1, não é cubo
    assert iscube(26) is False


def test_r1_quase_cubo_negativo_uma_unidade_abaixo_retorna_false():
    # -28 não é cubo (-27 é, -28 não)
    assert iscube(-28) is False


def test_r1_quase_cubo_negativo_uma_unidade_acima_retorna_false():
    # -26 não é cubo (-27 é, -26 não)
    assert iscube(-26) is False


# R1 — Cubos grandes

def test_r1_cubo_grande_1000_retorna_true():
    # 1000 = 10**3
    assert iscube(1000) is True


def test_r1_cubo_grande_negativo_menos_1000_retorna_true():
    # -1000 = (-10)**3
    assert iscube(-1000) is True


def test_r1_nao_cubo_grande_999_retorna_false():
    # 999 = 1000 - 1, não é cubo
    assert iscube(999) is False
