import pytest
from alvo import rounded_avg


# R1 — Média dos inteiros de n até m (inclusive), arredondada ao inteiro mais
# próximo e convertida para binário (string com prefixo "0b"). Se n > m, retorna -1.

def test_r1_exemplo_1_5_retorna_0b11():
    # média de 1..5 = 3 -> "0b11"
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20_retorna_0b1111():
    # média de 10..20 = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    # média de 20..33 = 26.5 -> arredondado para 26 (arredondamento half-to-even) -> "0b11010"
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_n_maior_que_m_retorna_menos_um():
    # Exemplo da docstring: n > m deve retornar -1
    assert rounded_avg(7, 5) == -1


def test_r1_n_igual_m_retorna_o_proprio_valor_em_binario():
    # Média de um único inteiro é o próprio inteiro
    assert rounded_avg(5, 5) == "0b101"


def test_r1_n_igual_m_igual_a_1():
    # Fronteira inferior: média de 1..1 = 1 -> "0b1"
    assert rounded_avg(1, 1) == "0b1"


def test_r1_intervalo_dois_inteiros_arredonda_media():
    # média de 1..2 = 1.5 -> arredondado para 2 (half-to-even) -> "0b10"
    assert rounded_avg(1, 2) == "0b10"


def test_r1_resultado_e_string_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_n_maior_que_m_retorna_inteiro_menos_um_nao_string():
    resultado = rounded_avg(100, 1)
    assert resultado == -1
    assert not isinstance(resultado, str)
