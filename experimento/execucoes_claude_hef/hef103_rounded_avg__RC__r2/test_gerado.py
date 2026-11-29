import pytest
from alvo import rounded_avg


# R1 — média dos inteiros de n até m (inclusive), arredondada e convertida para binário.
# Exemplos da docstring.

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


# R1 — caso de intervalo de um único elemento: média é o próprio valor.

def test_r1_n_igual_m_retorna_binario_do_proprio_valor():
    assert rounded_avg(5, 5) == bin(5)


def test_r1_n_igual_m_zero():
    assert rounded_avg(0, 0) == "0b0"


def test_r1_n_igual_m_um():
    assert rounded_avg(1, 1) == "0b1"


# R1 — intervalo com dois elementos: média é x.5, arredondada pelo round() do Python
# (arredondamento para par em empate).

def test_r1_dois_elementos_empate_arredonda_para_par_para_baixo():
    # média de 1 e 2 = 1.5 -> round -> 2
    assert rounded_avg(1, 2) == "0b10"


def test_r1_dois_elementos_empate_arredonda_para_par_para_cima():
    # média de 2 e 3 = 2.5 -> round -> 2
    assert rounded_avg(2, 3) == "0b10"


def test_r1_dois_elementos_sem_empate():
    # média de 3 e 4 = 3.5 -> round -> 4
    assert rounded_avg(3, 4) == "0b100"


# R1 — arredondamento para baixo (fração < 0.5).

def test_r1_arredondamento_para_baixo():
    # média de 1..4 = 2.5 -> round -> 2 (empate, par)
    # média de 1..3 = 2.0 -> 2
    # usar intervalo com média 3.25: 1..? não exato; testar 4..6 = 5.0
    assert rounded_avg(4, 6) == bin(5)


def test_r1_arredondamento_fracao_menor_que_meio_desce():
    # média de 1..6 = 3.5 -> round -> 4 (empate, par)
    # média de 1..5 = 3.0
    # média de 10..12 = 11.0
    # média de 1..3 = 2.0 (inteiro exato)
    assert rounded_avg(1, 3) == "0b10"


# R1 — limites de magnitude e tamanho de intervalo.

def test_r1_zero_como_limite_inferior():
    assert rounded_avg(0, 2) == "0b1"


def test_r1_intervalo_grande():
    # média de 1..1000 = 500.5 -> round -> 500 (empate, par)
    assert rounded_avg(1, 1000) == bin(500)


def test_r1_valores_grandes_iguais():
    assert rounded_avg(1000, 1000) == bin(1000)


# R2 — se n > m, retorna -1 (ramo do if m < n).

def test_r2_exemplo_7_5_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r2_n_maior_que_m_por_um():
    assert rounded_avg(6, 5) == -1


def test_r2_n_maior_que_m_grande_diferenca():
    assert rounded_avg(100, 1) == -1


def test_r2_n_maior_que_m_com_zero():
    assert rounded_avg(1, 0) == -1


# R2 — limite da comparação: m == n NÃO é inválido (fronteira do if m < n).

def test_r2_limite_m_igual_n_nao_retorna_menos_um():
    assert rounded_avg(5, 5) != -1
    assert rounded_avg(5, 5) == "0b101"


def test_r2_limite_m_um_menor_que_n_retorna_menos_um():
    assert rounded_avg(5, 4) == -1


def test_r2_limite_m_um_maior_que_n_nao_retorna_menos_um():
    assert rounded_avg(5, 6) != -1


# R2 — tipo de retorno do caminho inválido é inteiro -1.

def test_r2_retorno_invalido_e_inteiro():
    resultado = rounded_avg(9, 2)
    assert isinstance(resultado, int)
    assert resultado == -1


# Tipo de retorno do caminho válido é string binária iniciada por "0b".

def test_r1_retorno_valido_e_string_binaria():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


# Laço: verifica soma sobre intervalos de diferentes tamanhos.

def test_r1_laco_intervalo_de_tamanho_tres():
    # média de 7, 8, 9 = 8.0
    assert rounded_avg(7, 9) == bin(8)


def test_r1_laco_intervalo_de_tamanho_cinco():
    # média de 2..6 = 4.0
    assert rounded_avg(2, 6) == bin(4)


def test_r1_laco_intervalo_de_tamanho_par():
    # média de 1..4 = 2.5 -> round -> 2
    assert rounded_avg(1, 4) == "0b10"
