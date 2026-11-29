import pytest
from alvo import rounded_avg


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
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
# R1 — Caminho "n > m" (if m < n: return -1)
# ---------------------------------------------------------------------------

def test_r1_n_maior_que_m_por_um_retorna_menos_1():
    # valor-limite: m == n - 1
    assert rounded_avg(5, 4) == -1


def test_r1_n_maior_que_m_grande_diferenca_retorna_menos_1():
    assert rounded_avg(100, 1) == -1


def test_r1_n_igual_m_nao_retorna_menos_1():
    # valor-limite: m == n (condição m < n é falsa)
    assert rounded_avg(5, 5) == "0b101"




# ---------------------------------------------------------------------------
# R1 — Caso n == m (laço com uma única iteração)
# ---------------------------------------------------------------------------

def test_r1_n_igual_m_um():
    assert rounded_avg(1, 1) == "0b1"


def test_r1_n_igual_m_zero():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_n_igual_m_grande():
    assert rounded_avg(1000, 1000) == bin(1000)


# ---------------------------------------------------------------------------
# R1 — Laço e média (somatório de n até m, divisão por m - n + 1)
# ---------------------------------------------------------------------------

def test_r1_media_de_dois_valores_consecutivos():
    # média de 1 e 2 = 1.5 -> round(1.5) = 2 (banker's rounding)
    assert rounded_avg(1, 2) == "0b10"


def test_r1_media_de_tres_valores():
    # média de 1,2,3 = 2.0
    assert rounded_avg(1, 3) == "0b10"


def test_r1_media_de_intervalo_a_partir_de_zero():
    # média de 0,1,2 = 1.0
    assert rounded_avg(0, 2) == "0b1"


def test_r1_intervalo_com_zero_e_um():
    # média de 0 e 1 = 0.5 -> round(0.5) = 0 (arredondamento para par)
    assert rounded_avg(0, 1) == "0b0"


def test_r1_media_inteira_sem_arredondamento():
    # média de 10..20 = 15.0
    assert rounded_avg(10, 20) == bin(15)


# ---------------------------------------------------------------------------
# R1 — Arredondamento (round com empate: arredonda para o par mais próximo)
# ---------------------------------------------------------------------------

def test_r1_arredondamento_para_baixo_quando_fracao_menor_que_meio():
    # média de 1,2,3,4 = 2.5 -> round(2.5) = 2 (empate, para par)
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_empate_para_par_superior():
    # média de 2,3,4,5 = 3.5 -> round(3.5) = 4 (empate, para par)
    assert rounded_avg(2, 5) == "0b100"


def test_r1_arredondamento_para_cima_fracao_maior_que_meio():
    # média de 1,2 ,3,4,5,6 = 3.5 -> round(3.5) = 4
    assert rounded_avg(1, 6) == "0b100"


def test_r1_arredondamento_fracao_abaixo_de_meio():
    # média de 1..3 = 2.0; média de 1..4 = 2.5 -> 2; média de 1..5 = 3.0
    assert rounded_avg(1, 5) == "0b11"


# ---------------------------------------------------------------------------
# R1 — Formato de saída (bin())
# ---------------------------------------------------------------------------

def test_r1_saida_e_string_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_saida_zero_tem_prefixo_0b():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_saida_potencia_de_dois():
    # média de 4..4 = 4 -> "0b100"
    assert rounded_avg(4, 4) == "0b100"


# ---------------------------------------------------------------------------
# R1 — Retorno -1 é inteiro (não string)
# ---------------------------------------------------------------------------

def test_r1_retorno_menos_1_e_inteiro():
    resultado = rounded_avg(3, 1)
    assert resultado == -1
    assert isinstance(resultado, int)
    assert not isinstance(resultado, str)
