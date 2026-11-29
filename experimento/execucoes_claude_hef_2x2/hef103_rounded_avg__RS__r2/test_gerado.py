import pytest
from alvo import rounded_avg


# R1 — média dos inteiros de n até m (inclusive), arredondada e convertida para binário.
# Caminho: m >= n, laço de soma, bin(round(...)).

def test_r1_exemplo_1_5_retorna_0b11():
    assert rounded_avg(1, 5) == "0b11"


def test_r1_exemplo_10_20_retorna_0b1111():
    assert rounded_avg(10, 20) == "0b1111"


def test_r1_exemplo_20_33_retorna_0b11010():
    assert rounded_avg(20, 33) == "0b11010"


def test_r1_intervalo_de_um_elemento_n_igual_m():
    # Média de um único inteiro é o próprio inteiro.
    assert rounded_avg(7, 7) == bin(7)
    assert rounded_avg(1, 1) == "0b1"


def test_r1_intervalo_de_dois_elementos():
    # Média de 1 e 2 é 1.5; round(1.5) == 2 (arredondamento para par do Python).
    assert rounded_avg(1, 2) == "0b10"


def test_r1_arredondamento_para_baixo_quando_fracao_menor_que_meio():
    # Média de 1,2,3,4 = 2.5 -> round(2.5) == 2 (banker's rounding).
    assert rounded_avg(1, 4) == "0b10"


def test_r1_arredondamento_para_cima_quando_fracao_maior_que_meio():
    # Média de 1..6 = 3.5 -> round(3.5) == 4.
    assert rounded_avg(1, 6) == "0b100"


def test_r1_arredondamento_para_par_em_meio_exato_para_baixo():
    # Média de 2..4 = 3.0 (sem fração); verifica resultado exato.
    assert rounded_avg(2, 4) == "0b11"


def test_r1_media_inteira_sem_arredondamento():
    # Média de 3..5 = 4.0.
    assert rounded_avg(3, 5) == "0b100"


def test_r1_resultado_zero_quando_media_arredonda_para_zero():
    # Entrada positiva com n=0 é possível pelo código (não há validação de positividade).
    # Média de 0..0 = 0 -> bin(0).
    assert rounded_avg(0, 0) == "0b0"


def test_r1_resultado_zero_com_media_fracionaria_pequena():
    # Média de 0..1 = 0.5 -> round(0.5) == 0 (arredondamento para par).
    assert rounded_avg(0, 1) == "0b0"


def test_r1_intervalo_grande_retorna_binario_correto():
    # Média de 1..100 = 50.5 -> round(50.5) == 50 (arredondamento para par).
    assert rounded_avg(1, 100) == "0b110010"


def test_r1_intervalo_grande_com_arredondamento_para_cima():
    # Média de 1..99 = 50.0 -> 50.
    assert rounded_avg(1, 99) == "0b110010"


def test_r1_resultado_e_string_com_prefixo_0b():
    resultado = rounded_avg(1, 5)
    assert isinstance(resultado, str)
    assert resultado.startswith("0b")


# R1 — caminho do laço: a soma deve cobrir exatamente n..m inclusive.

def test_r1_soma_inclui_extremos_n_e_m():
    # Média de 5..5 deve ser 5, provando que n é incluído.
    assert rounded_avg(5, 5) == "0b101"
    # Média de 4..6 = 5.0; provando que m é incluído (senão seria 4.5 -> 4).
    assert rounded_avg(4, 6) == "0b101"


def test_r1_intervalo_com_n_maior_que_zero_e_pequeno():
    # Média de 2..3 = 2.5 -> round(2.5) == 2.
    assert rounded_avg(2, 3) == "0b10"


# R2 — se n > m, retorna -1 (inteiro, não string).

def test_r2_n_maior_que_m_retorna_menos_um():
    assert rounded_avg(7, 5) == -1


def test_r2_n_maior_que_m_retorna_tipo_inteiro():
    resultado = rounded_avg(7, 5)
    assert resultado == -1
    assert isinstance(resultado, int)
    assert not isinstance(resultado, str)


def test_r2_n_maior_que_m_por_um_retorna_menos_um():
    # Limite: n = m + 1.
    assert rounded_avg(6, 5) == -1


def test_r2_n_maior_que_m_com_grande_diferenca_retorna_menos_um():
    assert rounded_avg(100, 1) == -1


def test_r2_n_maior_que_m_com_zero_retorna_menos_um():
    assert rounded_avg(1, 0) == -1


# R2 — limite da comparação m < n: n == m NÃO deve retornar -1.

def test_r2_limite_n_igual_m_nao_retorna_menos_um():
    # Limite exato da condição m < n: igualdade não dispara o retorno -1.
    assert rounded_avg(5, 5) != -1
    assert rounded_avg(5, 5) == "0b101"


def test_r2_limite_n_menor_que_m_por_um_nao_retorna_menos_um():
    # Limite: m = n + 1, deve calcular normalmente.
    assert rounded_avg(5, 6) != -1
    assert rounded_avg(5, 6) == "0b101"


# Entradas inválidas / de tipo não tratadas explicitamente pela regra.

def test_entrada_nao_inteira_em_n_levanta_erro():
    # O código não valida tipo; range() exige inteiros.
    with pytest.raises(TypeError):
        rounded_avg(1.5, 5)


def test_entrada_nao_inteira_em_m_levanta_erro():
    with pytest.raises(TypeError):
        rounded_avg(1, 5.5)


def test_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        rounded_avg(None, 5)


def test_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        rounded_avg("1", "5")


def test_entrada_negativa_comportamento_atual():
    # Negativos não são tratados pela regra (são "positivos" por especificação).
    # O código atual calcula normalmente: média de -2..2 = 0.
    assert rounded_avg(-2, 2) == "0b0"


def test_entrada_negativa_n_maior_que_m_retorna_menos_um():
    assert rounded_avg(-1, -5) == -1
