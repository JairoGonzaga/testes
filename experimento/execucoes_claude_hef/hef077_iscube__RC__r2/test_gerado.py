import pytest
from alvo import iscube


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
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
# R1 - Caminho do ramo de valor absoluto (a = abs(a))
# ---------------------------------------------------------------------------

def test_r1_negativo_cubo_perfeito_retorna_true():
    # a < 0: abs converte para positivo antes da verificação
    assert iscube(-8) is True


def test_r1_negativo_nao_cubo_retorna_false():
    assert iscube(-2) is False


def test_r1_negativo_grande_cubo_retorna_true():
    assert iscube(-1000) is True


def test_r1_negativo_grande_nao_cubo_retorna_false():
    assert iscube(-999) is False


def test_r1_zero_retorna_true():
    # a == 0: limite entre negativo e positivo
    assert iscube(0) is True


def test_r1_positivo_minimo_retorna_true():
    # menor valor positivo que é cubo
    assert iscube(1) is True


def test_r1_menos_um_limite_negativo_retorna_true():
    # menor magnitude negativa que é cubo
    assert iscube(-1) is True


# ---------------------------------------------------------------------------
# R1 - Caminho de verdadeiro e falso da comparação final
# ---------------------------------------------------------------------------

def test_r1_cubo_perfeito_positivo_retorna_true():
    assert iscube(27) is True


def test_r1_cubo_perfeito_grande_retorna_true():
    assert iscube(1000000) is True


def test_r1_quadrado_perfeito_nao_cubo_retorna_false():
    # 4 = 2**2, não é cubo
    assert iscube(4) is False


def test_r1_quadrado_grande_nao_cubo_retorna_false():
    # 1024 = 2**10, não é cubo
    assert iscube(1024) is False


def test_r1_vizinho_inferior_de_cubo_retorna_false():
    # 63 está logo abaixo de 64 = 4**3
    assert iscube(63) is False


def test_r1_vizinho_superior_de_cubo_retorna_false():
    # 65 está logo acima de 64 = 4**3
    assert iscube(65) is False


def test_r1_vizinho_inferior_de_cubo_negativo_retorna_false():
    assert iscube(-63) is False


def test_r1_vizinho_superior_de_cubo_negativo_retorna_false():
    assert iscube(-65) is False


def test_r1_cubo_de_numero_negativo_retorna_true():
    # (-5)**3 == -125, abs -> 125 == 5**3
    assert iscube(-125) is True


def test_r1_cubo_de_numero_positivo_retorna_true():
    # 5**3 == 125
    assert iscube(125) is True


# ---------------------------------------------------------------------------
# R1 - Arredondamento de float (int(round(a ** (1/3))))
# ---------------------------------------------------------------------------

def test_r1_raiz_cubica_aproximada_nao_perfeita_retorna_false():
    # 2 não é cubo; raiz ~1.26 arredonda para 1, 1**3 != 2
    assert iscube(2) is False


def test_r1_valor_proximo_a_meio_do_intervalo_retorna_false():
    # 3 não é cubo; raiz ~1.44 arredonda para 1
    assert iscube(3) is False


def test_r1_valor_entre_cubos_consecutivos_retorna_false():
    # entre 8 (2**3) e 27 (3**3)
    assert iscube(15) is False


def test_r1_valor_entre_cubos_consecutivos_negativo_retorna_false():
    assert iscube(-15) is False


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada (comportamento atual com int e float)
# ---------------------------------------------------------------------------

def test_r1_float_cubo_exato_retorna_true():
    # 8.0 == 2**3, comparação int ** 3 == float resulta em True
    assert iscube(8.0) is True


def test_r1_float_nao_cubo_retorna_false():
    assert iscube(8.5) is False


def test_r1_float_negativo_cubo_exato_retorna_true():
    assert iscube(-27.0) is True


def test_r1_float_zero_retorna_true():
    assert iscube(0.0) is True


# ---------------------------------------------------------------------------
# R1 - Entradas grandes (faixa de precisão)
# ---------------------------------------------------------------------------

def test_r1_cubo_grande_positivo_retorna_true():
    assert iscube(10 ** 9) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(10 ** 9)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(10 ** 9 + 1) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (o código não as trata; comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # abs(None) não é suportado pelo código atual
    with pytest.raises(TypeError):
        iscube(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        iscube("8")
