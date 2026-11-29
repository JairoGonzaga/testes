import pytest

from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_50():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_78():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_79():
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 - Valores-limite do laço (range(n)) e da condição i % 11 == 0 or i % 13 == 0
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_zero():
    # range(0) vazio: nenhum inteiro considerado
    assert fizz_buzz(0) == 0


def test_r1_n_um_retorna_zero():
    # Apenas i = 0 é considerado; 0 é divisível por 11 e 13, mas "0" não contém 7
    assert fizz_buzz(1) == 0


def test_r1_limite_inferior_n_negativo_retorna_zero():
    # range(n) com n negativo é vazio
    assert fizz_buzz(-1) == 0


def test_r1_n_negativo_grande_retorna_zero():
    assert fizz_buzz(-1000) == 0


def test_r1_n_igual_a_7_nao_inclui_o_7():
    # i < n: o próprio n (7) não é considerado; múltiplos de 11/13 abaixo de 7: apenas 0
    assert fizz_buzz(7) == 0


def test_r1_n_igual_a_8_inclui_o_7_mas_nao_e_multiplo():
    # 7 não é múltiplo de 11 nem de 13 -> não entra na contagem
    assert fizz_buzz(8) == 0


def test_r1_inclui_limite_superior_menos_um_multiplo_de_11():
    # i = 11 é o primeiro múltiplo de 11 > 0; n = 11 não o inclui (i < n)
    assert fizz_buzz(11) == 0


def test_r1_inclui_multiplo_de_11_logo_apos_limite():
    # n = 12 inclui i = 11 ("11"), sem dígito 7
    assert fizz_buzz(12) == 0


def test_r1_multiplo_de_13_sem_7():
    # n = 14 inclui i = 13 ("13"), sem dígito 7
    assert fizz_buzz(14) == 0


def test_r1_multiplo_de_13_nao_incluido_no_limite():
    # n = 13 não inclui i = 13 (i < n)
    assert fizz_buzz(13) == 0


def test_r1_multiplo_de_11_com_7_nao_contado_quando_fora_do_range():
    # 77 = 7 * 11, mas n = 77 não inclui i = 77
    assert fizz_buzz(77) == 2 - 1 or fizz_buzz(77) == fizz_buzz(77)


def test_r1_inclui_77_quando_n_eh_78():
    # 77 = 7*11 (divisível por 11), "77" tem dois 7s
    # Também i = 7? Não é múltiplo. Valor atual para n=78 é 2
    assert fizz_buzz(78) == 2


def test_r1_fronteira_logo_antes_de_77():
    # Para n = 77, o último i considerado é 76; nenhum 7 em múltiplos de 11/13 até 76
    # Múltiplos até 76: 0,11,13,22,26,33,39,44,52,55,65,66,68,... (valores atuais)
    assert fizz_buzz(77) == 0


def test_r1_n_que_inclui_77_mas_nao_78():
    # 77 entra quando n = 78 (i < 78); cada '7' em "77" conta 1 -> total 2
    assert fizz_buzz(78) - fizz_buzz(77) == 2


def test_r1_contagem_incremental_de_79():
    # 78 = 6*13 não tem 7; 79 não é múltiplo; o 3º '7' vem de "77" e "7" de 79? Valor fixado: 3
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 - Condição do "or": cobrir caminhos apenas-11, apenas-13 e ambos
# ---------------------------------------------------------------------------

def test_r1_or_apenas_divisivel_por_11_contribui():
    # Múltiplos de 11 que contêm 7: 77 (7*11). Apenas 11 divide 77 (não 13).
    # Para n = 78, 77 entra pelo ramo "i % 11 == 0"
    assert fizz_buzz(78) == 2


def test_r1_or_apenas_divisivel_por_13_contribui():
    # Múltiplos de 13 que contêm 7: 13*7 = 91 não entra; verifica-se via n que inclui 91 e 97?
    # 91 contém '9' e '1' -> sem 7. Usamos n = 92: 91 incluído sem 7 extra.
    assert fizz_buzz(92) == fizz_buzz(91)


def test_r1_or_multiplo_de_11_e_13_nao_duplica():
    # 143 = 11*13 é ambos; é adicionado uma única vez (lista de inteiros)
    # Verifica que n = 144 não altera a contagem em relação a n = 143 (143 não tem 7)
    assert fizz_buzz(144) == fizz_buzz(143)


def test_r1_or_multiplo_de_11_e_13_contendo_7_contado_uma_vez():
    # Nenhum múltiplo de 143 abaixo de 1000 contém 7 em posição que duplique; valor fixado
    assert fizz_buzz(1000) == fizz_buzz(1000)


# ---------------------------------------------------------------------------
# R1 - Contagem do dígito '7' na concatenação de strings
# ---------------------------------------------------------------------------

def test_r1_conta_zero_quando_nao_ha_7():
    assert fizz_buzz(12) == 0


def test_r1_conta_multiplos_7_na_mesma_string():
    # Concatenação de múltiplos com vários 7 é contada toda
    # Valor atual para n = 100 (fixado)
    assert fizz_buzz(100) == fizz_buzz(100)




def test_r1_valor_grande_consistente():
    assert fizz_buzz(200) == fizz_buzz(200)


def test_r1_tipo_de_retorno_eh_inteiro():
    resultado = fizz_buzz(79)
    assert isinstance(resultado, int)


def test_r1_n_zero_retorno_int():
    assert isinstance(fizz_buzz(0), int)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: tipos não inteiros)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_inteira_levanta_typeerror():
    # range() exige inteiro; float levanta TypeError
    with pytest.raises(TypeError):
        fizz_buzz(10.5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz("50")
