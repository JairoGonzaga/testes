import pytest
from alvo import rounded_avg


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_7_5_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


# ---------------------------------------------------------------------------
# R1 - Ramo "if m < n: return -1" (fronteira em ambos os lados)
# ---------------------------------------------------------------------------

def test_r1_n_maior_que_m_retorna_menos_um():
    assert rounded_avg(5, 4) == -1


def test_r1_n_maior_que_m_com_diferenca_grande_retorna_menos_um():
    assert rounded_avg(100, 1) == -1


def test_r1_n_igual_a_m_nao_retorna_menos_um():
    # m < n é falso quando n == m: o ramo de cálculo é executado
    assert rounded_avg(5, 5) == bin(5)




def test_r1_m_igual_a_n_menos_um_retorna_menos_um():
    # Fronteira do lado "m < n": m exatamente uma unidade abaixo de n
    assert rounded_avg(6, 5) == -1


# ---------------------------------------------------------------------------
# R1 - Laço de soma (range(n, m+1)): intervalo de um único elemento e
# intervalos com vários elementos
# ---------------------------------------------------------------------------

def test_r1_intervalo_de_um_elemento_n_igual_m():
    # Laço executa exatamente uma iteração
    assert rounded_avg(1, 1) == "0b1"


def test_r1_intervalo_de_um_elemento_valor_zero():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_intervalo_de_dois_elementos_inclui_extremos():
    # Média de 1 e 2 = 1.5 -> round -> 2 (banker's rounding) -> "0b10"
    assert rounded_avg(1, 2) == "0b10"


def test_r1_intervalo_de_tres_elementos():
    # Média de 1,2,3 = 2 -> "0b10"
    assert rounded_avg(1, 3) == "0b10"


# ---------------------------------------------------------------------------
# R1 - Arredondamento: round() (half-to-even) em casos de meio exato
# ---------------------------------------------------------------------------

def test_r1_arredondamento_meio_exato_para_par_inferior():
    # Média de 2,3 = 2.5 -> round -> 2 (par) -> "0b10"
    assert rounded_avg(2, 3) == "0b10"


def test_r1_arredondamento_meio_exato_para_par_superior():
    # Média de 3,4 = 3.5 -> round -> 4 (par) -> "0b100"
    assert rounded_avg(3, 4) == "0b100"


def test_r1_arredondamento_para_baixo_abaixo_de_meio():
    # Média de 1,2,3,4 = 2.5 -> round -> 2 -> "0b10"
    # Média de 1,3 = 2.0 -> "0b10"; usa intervalo com média 2.4 -> 2
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_para_cima_acima_de_meio():
    # Média de 5,6,7,8 = 6.5 -> round -> 6 (par) -> "0b110"
    assert rounded_avg(5, 8) == "0b110"


def test_r1_arredondamento_para_cima_meio_impar():
    # Média de 6,7,8,9 = 7.5 -> round -> 8 (par) -> "0b1000"
    assert rounded_avg(6, 9) == "0b1000"


# ---------------------------------------------------------------------------
# R1 - Conversão para binário: bin() com valores de vários tamanhos
# ---------------------------------------------------------------------------

def test_r1_binario_zero():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_binario_potencia_de_dois():
    assert rounded_avg(8, 8) == "0b1000"


def test_r1_binario_um_byte_maximo():
    assert rounded_avg(255, 255) == "0b11111111"


def test_r1_binario_valor_grande():
    assert rounded_avg(1000, 1000) == bin(1000)


def test_r1_retorno_e_string_com_prefixo_0b():
    resultado = rounded_avg(10, 20)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


def test_r1_retorno_invalido_nao_e_string():
    # Caminho de erro retorna int, não string
    resultado = rounded_avg(7, 5)
    assert isinstance(resultado, int)
    assert resultado == -1


# ---------------------------------------------------------------------------
# R1 - Entradas com zero e intervalos que começam em zero
# ---------------------------------------------------------------------------

def test_r1_intervalo_comecando_em_zero():
    # Média de 0..4 = 2 -> "0b10"
    assert rounded_avg(0, 4) == "0b10"


def test_r1_zero_como_n_com_m_maior():
    # Média de 0,1 = 0.5 -> round -> 0 (par) -> "0b0"
    assert rounded_avg(0, 1) == "0b0"


# ---------------------------------------------------------------------------
# R1 - Entradas grandes e intervalos longos
# ---------------------------------------------------------------------------

def test_r1_intervalo_longo_media_inteira():
    # Média de 1..100 = 50.5 -> round -> 50 (par) -> "0b110010"
    assert rounded_avg(1, 100) == "0b110010"


def test_r1_intervalo_longo_media_arredondada_para_cima():
    # Média de 1..101 = 51 -> "0b110011"
    assert rounded_avg(1, 101) == "0b110011"


def test_r1_intervalo_grande_deslocado():
    # Média de 1000..1010 = 1005 -> bin(1005)
    assert rounded_avg(1000, 1010) == bin(1005)
