import pytest
from alvo import rounded_avg


# R1 — Média dos inteiros de n até m (inclusive), arredondada para o inteiro
# mais próximo e convertida para binário (string "0b...").
# R1 — Se n > m, retornar -1.


def test_r1_exemplo_1_5():
    # média de 1..5 = 3 -> "0b11"
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_7_5_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r1_exemplo_10_20():
    # média de 10..20 = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33():
    # média de 20..33 = 26.5 -> arredondada para 26 ou 27 conforme regra de
    # arredondamento; o exemplo da docstring indica "0b11010" (26)
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_intervalo_de_um_elemento_n_igual_m():
    # média de n..n = n -> bin(n)
    assert rounded_avg(5, 5) == "0b101"


def test_r1_n_igual_m_um():
    # valor-limite: menor inteiro positivo
    assert rounded_avg(1, 1) == "0b1"


def test_r1_n_maior_que_m_por_um_retorna_menos_um():
    # valor-limite da condição n > m
    assert rounded_avg(6, 5) == -1


def test_r1_n_maior_que_m_grande_diferenca_retorna_menos_um():
    assert rounded_avg(100, 1) == -1


def test_r1_resultado_e_string_binaria_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_inicio_e_fim_consecutivos():
    # média de 1..2 = 1.5 -> arredondamento para o inteiro mais próximo
    # resulta em 2 (ou 1 pelo arredondamento para par); aceitamos ambos
    # apenas se a regra for estritamente seguida pelo exemplo: verificamos
    # que o resultado é uma das representações binárias válidas.
    assert rounded_avg(1, 2) in ("0b1", "0b10")


def test_r1_faixa_com_media_inteira_par():
    # média de 2..4 = 3 -> "0b11"
    assert rounded_avg(2, 4) == "0b11"
