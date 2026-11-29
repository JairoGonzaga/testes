import pytest

from alvo import rounded_avg


# R1 — Média dos inteiros de n a m (inclusive), arredondada ao inteiro mais
# próximo e convertida para binário (string "0b...").
# Se n > m, retorna -1.


def test_r1_exemplo_1_5_retorna_0b11():
    # média de 1..5 = 3 -> "0b11"
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20_retorna_0b1111():
    # média de 10..20 = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    # média de 20..33 = 26.5 -> arredondado para 26 (arredondamento half-to-even) -> "0b11010"
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_resultado_e_string_binaria():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_mesmo_valor_n_igual_m():
    # média de n..n = n
    assert rounded_avg(7, 7) == bin(7)


def test_r1_intervalo_de_dois_elementos_arredonda_media():
    # média de 1..2 = 1.5 -> arredondado para 2 (half-to-even) -> "0b10"
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_dois_elementos_com_media_inteira():
    # média de 2..4 = 3 -> "0b11"
    assert rounded_avg(2, 4) == "0b11"


def test_r1_valor_arredondado_para_baixo():
    # média de 1..3 = 2 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


def test_r1_limite_n_igual_1_m_igual_1():
    assert rounded_avg(1, 1) == "0b1"


# R1 (fronteira) — n > m deve retornar -1


def test_r1_n_maior_que_m_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r1_n_maior_que_m_com_diferenca_de_um():
    assert rounded_avg(5, 4) == -1


def test_r1_n_maior_que_m_grandes_valores():
    assert rounded_avg(100, 1) == -1


# R1 (fronteira) — n == m é válido (não é n > m)


def test_r1_n_igual_m_nao_retorna_menos_um():
    assert rounded_avg(5, 5) != -1
    assert rounded_avg(5, 5) == "0b101"
