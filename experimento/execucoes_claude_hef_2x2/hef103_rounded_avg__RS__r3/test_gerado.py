import pytest
from alvo import rounded_avg


# R1 — Média dos inteiros de n até m (inclusive), arredondada e convertida para binário.
# Retorno: string "0b..." quando n <= m; -1 quando n > m.


# ---------------------------------------------------------------------------
# Exemplos da docstring (R1)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_a_5():
    # média de 1..5 = 3.0 -> round = 3 -> "0b11"
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_a_20():
    # média de 10..20 = 15.0 -> round = 15 -> "0b1111"
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_a_33():
    # média de 20..33 = 26.5 -> round (half-to-even) = 26 -> "0b11010"
    assert rounded_avg(20, 33) == "0b11010"


# ---------------------------------------------------------------------------
# Caminho if m < n (R1: retorno -1)
# ---------------------------------------------------------------------------

def test_r1_n_maior_que_m_exemplo_docstring():
    # Exemplo da docstring: rounded_avg(7, 5) => -1
    assert rounded_avg(7, 5) == -1


def test_r1_n_maior_que_m_diferenca_minima():
    # Limite logo acima do ramo de igualdade: m = n - 1
    assert rounded_avg(6, 5) == -1


def test_r1_n_maior_que_m_diferenca_grande():
    assert rounded_avg(100, 1) == -1


def test_r1_limite_m_igual_n_nao_retorna_menos_um():
    # Limite do comparador m < n: com m == n o ramo de -1 NÃO é tomado
    assert rounded_avg(5, 5) != -1


# ---------------------------------------------------------------------------
# Laço for e acumulação (R1) — caminhos com intervalos de diferentes tamanhos
# ---------------------------------------------------------------------------

def test_r1_intervalo_de_um_elemento_n_igual_m():
    # range(n, n+1) tem um único elemento: média = n
    assert rounded_avg(5, 5) == "0b101"


def test_r1_intervalo_de_um_elemento_zero():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_intervalo_de_dois_elementos():
    # média de 1..2 = 1.5 -> round (half-to-even) = 2 -> "0b10"
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_dois_elementos_meio_par():
    # média de 2..3 = 2.5 -> round (half-to-even) = 2 -> "0b10"
    assert rounded_avg(2, 3) == "0b10"


def test_r1_intervalo_de_tres_elementos():
    # média de 1..3 = 2.0 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


# ---------------------------------------------------------------------------
# Arredondamento (round) — casos de meio exato e de não-meio
# ---------------------------------------------------------------------------

def test_r1_arredondamento_para_baixo_quando_abaixo_da_metade():
    # média de 1..4 = 2.5 -> round = 2 -> "0b10" (meio, arredonda para par)
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_para_cima_quando_acima_da_metade():
    # média de 1..6 = 3.5 -> round = 4 -> "0b100" (meio, arredonda para par)
    assert rounded_avg(1, 6) == "0b100"


def test_r1_arredondamento_meio_para_par_impar_para_par():
    # média de 1..8 = 4.5 -> round = 4 -> "0b100"
    assert rounded_avg(1, 8) == "0b100"


def test_r1_arredondamento_meio_para_par_par_permanece():
    # média de 1..10 = 5.5 -> round = 6 -> "0b110"
    assert rounded_avg(1, 10) == "0b110"


def test_r1_arredondamento_nao_meio_para_cima():
    # média de 1..7 = 4.0 exato -> "0b100"; usa intervalo assimétrico
    # média de 2..4 = 3.0 -> "0b11"
    assert rounded_avg(2, 4) == "0b11"


def test_r1_arredondamento_fracao_abaixo_de_meio():
    # média de 1..3 = 2.0 (sem fração); usa 3..5 = 4.0 -> "0b100"
    assert rounded_avg(3, 5) == "0b100"


# ---------------------------------------------------------------------------
# Formato de retorno: string binária com prefixo "0b"
# ---------------------------------------------------------------------------

def test_r1_retorno_e_string_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_retorno_zero_binario():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_retorno_uma_potencia_de_dois():
    # média de 8..8 = 8 -> "0b1000"
    assert rounded_avg(8, 8) == "0b1000"


def test_r1_retorno_numero_grande():
    # média de 100..200 = 150.0 -> "0b10010110"
    assert rounded_avg(100, 200) == "0b10010110"


# ---------------------------------------------------------------------------
# Valores-limite da soma/média com faixas maiores
# ---------------------------------------------------------------------------

def test_r1_intervalo_grande_media_inteira():
    # média de 1..99 = 50.0 -> "0b110010"
    assert rounded_avg(1, 99) == "0b110010"


def test_r1_intervalo_grande_com_arredondamento():
    # média de 1..100 = 50.5 -> round (half-to-even) = 50 -> "0b110010"
    assert rounded_avg(1, 100) == "0b110010"


def test_r1_zero_como_limite_inferior():
    # média de 0..4 = 2.0 -> "0b10"
    assert rounded_avg(0, 4) == "0b10"
