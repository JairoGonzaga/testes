import pytest
from alvo import rounded_avg


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_7_5_retorna_menos_1():
    assert rounded_avg(7, 5) == -1


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


# ---------------------------------------------------------------------------
# R1 - Ramo "if m < n" (condicao de retorno -1)
# ---------------------------------------------------------------------------

def test_r1_ramo_m_menor_que_n_retorna_menos_1_com_diferenca_1():
    # Limite: m == n - 1 (menor que n por exatamente 1)
    assert rounded_avg(5, 4) == -1


def test_r1_ramo_m_menor_que_n_retorna_menos_1_com_diferenca_grande():
    assert rounded_avg(100, 1) == -1


def test_r1_ramo_m_igual_a_n_nao_retorna_menos_1():
    # Limite: m == n (fronteira da comparacao m < n, que e falsa)
    assert rounded_avg(5, 5) != -1
    assert rounded_avg(5, 5) == "0b101"


def test_r1_ramo_m_maior_que_n_por_1_nao_retorna_menos_1():
    # Limite: m == n + 1 (fronteira superior da comparacao falsa)
    assert rounded_avg(5, 6) != -1
    assert rounded_avg(5, 6) == "0b101"


# ---------------------------------------------------------------------------
# R1 - Laco de soma e arredondamento
# ---------------------------------------------------------------------------

def test_r1_intervalo_de_um_unico_inteiro_n_igual_m():
    # Laco executa uma unica iteracao; soma = n, media = n
    assert rounded_avg(1, 1) == "0b1"
    assert rounded_avg(10, 10) == "0b1010"


def test_r1_intervalo_de_dois_inteiros_media_fracionaria_arredonda_para_cima():
    # media de 1 e 2 = 1.5 -> round(1.5) = 2 (banker's rounding -> 2)
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_dois_inteiros_media_fracionaria_arredonda_para_baixo():
    # media de 2 e 3 = 2.5 -> round(2.5) = 2 (arredondamento par)
    assert rounded_avg(2, 3) == "0b10"


def test_r1_arredondamento_media_exatamente_inteira():
    # media de 3 e 5 = 4.0 -> 4
    assert rounded_avg(3, 5) == "0b100"


def test_r1_arredondamento_media_fracionaria_menor_que_meio():
    # media de 1..4 = 2.5 -> round(2.5) = 2
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_media_fracionaria_maior_que_meio():
    # media de 1..3 = 2.0 -> 2 ; media de 1..6 = 3.5 -> round(3.5) = 4
    assert rounded_avg(1, 6) == "0b100"


def test_r1_conversao_binaria_resultado_zero_nao_ocorre_com_inteiros_positivos():
    # Com inteiros positivos a media e sempre >= 1; garante prefixo "0b"
    resultado = rounded_avg(1, 1)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_retorno_e_string_binaria_com_prefixo_0b():
    resultado = rounded_avg(10, 20)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")
    assert int(resultado, 2) == 15


def test_r1_intervalo_grande_media_correta():
    # media de 1..1000 = 500.5 -> round(500.5) = 500 (arredondamento par)
    assert rounded_avg(1, 1000) == bin(500)


def test_r1_intervalo_iniciando_em_zero():
    # Entrada fora do dominio "positivo", mas o codigo atual a aceita:
    # media de 0..4 = 2.0 -> 2
    assert rounded_avg(0, 4) == "0b10"


def test_r1_valores_grandes_de_entrada():
    # media de 1000..1010 = 1005 -> "0b1111101101"
    assert rounded_avg(1000, 1010) == bin(1005)
