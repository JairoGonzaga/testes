import pytest
from alvo import even_odd_count


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_negativo_docstring():
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    assert even_odd_count(123) == (1, 2)


# ---------------------------------------------------------------------------
# R1 - Caminho do if (int(i) % 2 == 0): dígito par incrementa even_count
# ---------------------------------------------------------------------------

def test_r1_if_true_somente_digitos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_if_true_digito_zero_e_par():
    assert even_odd_count(0) == (1, 0)


def test_r1_if_true_digito_zero_dentro_do_numero():
    assert even_odd_count(10) == (1, 1)


def test_r1_if_true_par_com_zeros_repetidos():
    assert even_odd_count(200) == (3, 0)


# ---------------------------------------------------------------------------
# R1 - Caminho do else (int(i) % 2 != 0): dígito ímpar incrementa odd_count
# ---------------------------------------------------------------------------

def test_r1_else_somente_digitos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_else_digito_um_e_impar():
    assert even_odd_count(1) == (0, 1)


def test_r1_else_digito_nove_e_impar():
    assert even_odd_count(9) == (0, 1)


# ---------------------------------------------------------------------------
# R1 - Valores-limite dos dígitos (fronteira par/ímpar: 0/1, 8/9)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("digito, esperado", [
    (0, (1, 0)),
    (1, (0, 1)),
    (2, (1, 0)),
    (3, (0, 1)),
    (4, (1, 0)),
    (5, (0, 1)),
    (6, (1, 0)),
    (7, (0, 1)),
    (8, (1, 0)),
    (9, (0, 1)),
])
def test_r1_limites_de_cada_digito(digito, esperado):
    assert even_odd_count(digito) == esperado


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: número com um único dígito e número com muitos dígitos
# ---------------------------------------------------------------------------

def test_r1_laco_um_unico_digito():
    assert even_odd_count(7) == (0, 1)


def test_r1_laco_muitos_digitos():
    assert even_odd_count(1234567890) == (5, 5)


# ---------------------------------------------------------------------------
# R1 - Caminho do abs(): entradas negativas e positivas com mesmos dígitos
# ---------------------------------------------------------------------------

def test_r1_abs_negativo_igual_ao_positivo():
    assert even_odd_count(-123) == even_odd_count(123) == (1, 2)


def test_r1_abs_negativo_um_digito():
    assert even_odd_count(-5) == (0, 1)


def test_r1_abs_negativo_zero():
    assert even_odd_count(-0) == (1, 0)


def test_r1_abs_negativo_com_zeros():
    assert even_odd_count(-100) == (3, 0)


# ---------------------------------------------------------------------------
# R1 - Retorno: tupla de dois inteiros (ordem: (pares, ímpares))
# ---------------------------------------------------------------------------

def test_r1_retorno_e_tupla():
    resultado = even_odd_count(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_ordem_pares_depois_impares():
    assert even_odd_count(2) == (1, 0)
    assert even_odd_count(3) == (0, 1)


def test_r1_retorno_contagens_sao_inteiros():
    pares, impares = even_odd_count(-98765)
    assert isinstance(pares, int)
    assert isinstance(impares, int)


def test_r1_soma_das_contagens_igual_quantidade_de_digitos():
    assert sum(even_odd_count(987654321)) == len(str(987654321))


# ---------------------------------------------------------------------------
# R1 - Entradas com números grandes (sem limite de tamanho no código)
# ---------------------------------------------------------------------------

def test_r1_numero_grande():
    assert even_odd_count(10**20) == (21, 0)


def test_r1_numero_grande_negativo():
    assert even_odd_count(-(10**20)) == (21, 0)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: o código não as trata explicitamente
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_typeerror():
    # abs(float) funciona, mas str(float) inclui '.', e int('.') falha
    with pytest.raises(ValueError):
        even_odd_count(12.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_count("123")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_count(None)
