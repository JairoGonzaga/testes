import pytest
from alvo import generate_integers


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_ordem_crescente():
    # generate_integers(2, 8) => [2, 4, 6, 8]
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_argumentos_invertidos():
    # generate_integers(8, 2) => [2, 4, 6, 8]
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_intervalo_sem_pares_no_limite():
    # generate_integers(10, 14) => []
    assert generate_integers(10, 14) == []


# ---------------------------------------------------------------------------
# R1 — Caminhos de lower = max(2, min(a, b))
# ---------------------------------------------------------------------------

def test_r1_lower_usa_min_quando_a_menor_que_b():
    # min(a, b) = a = 3 > 2, então lower = 3; intervalo [3..6] -> pares 4, 6
    assert generate_integers(3, 6) == [4, 6]


def test_r1_lower_usa_min_quando_b_menor_que_a():
    # min(a, b) = b = 3 > 2, então lower = 3; intervalo [3..6] -> pares 4, 6
    assert generate_integers(6, 3) == [4, 6]


def test_r1_lower_piso_em_2_quando_min_menor_que_2():
    # min(a, b) = 0 < 2, lower = 2; intervalo [2..4] -> pares 2, 4
    assert generate_integers(0, 4) == [2, 4]


def test_r1_lower_piso_em_2_quando_min_igual_a_1():
    # min(a, b) = 1 < 2, lower = 2
    assert generate_integers(1, 4) == [2, 4]


def test_r1_lower_exatamente_2_limite_inferior():
    # min(a, b) = 2 == limite do max, lower = 2
    assert generate_integers(2, 4) == [2, 4]


def test_r1_lower_logo_acima_do_piso_3():
    # min(a, b) = 3, lower = 3 (fronteira logo acima do piso)
    assert generate_integers(3, 4) == [4]


# ---------------------------------------------------------------------------
# R1 — Caminhos de upper = min(8, max(a, b))
# ---------------------------------------------------------------------------

def test_r1_upper_usa_max_quando_a_menor_que_8():
    # max(a, b) = 6 < 8, upper = 6; intervalo [2..6] -> pares 2, 4, 6
    assert generate_integers(2, 6) == [2, 4, 6]


def test_r1_upper_usa_max_quando_b_menor_que_8_invertido():
    # max(a, b) = 6 < 8, upper = 6
    assert generate_integers(6, 2) == [2, 4, 6]


def test_r1_upper_teto_em_8_quando_max_maior_que_8():
    # max(a, b) = 10 > 8, upper = 8; intervalo [2..8] -> pares 2, 4, 6, 8
    assert generate_integers(2, 10) == [2, 4, 6, 8]


def test_r1_upper_teto_em_8_com_argumentos_invertidos():
    assert generate_integers(10, 2) == [2, 4, 6, 8]


def test_r1_upper_exatamente_8_limite_superior():
    # max(a, b) = 8 == teto, upper = 8
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_upper_logo_abaixo_do_teto_7():
    # max(a, b) = 7 < 8, upper = 7; intervalo [2..7] -> pares 2, 4, 6
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_upper_logo_acima_do_teto_9():
    # max(a, b) = 9 > 8, upper = 8
    assert generate_integers(2, 9) == [2, 4, 6, 8]


# ---------------------------------------------------------------------------
# R1 — Filtro de paridade (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_filtro_paridade_intervalo_impar_comeca_em_3():
    # lower = 3 (ímpar) não entra; 4 entra
    assert generate_integers(3, 5) == [4]


def test_r1_filtro_paridade_retorna_apenas_pares():
    result = generate_integers(2, 8)
    assert all(x % 2 == 0 for x in result)


def test_r1_filtro_paridade_intervalo_so_impares_resulta_vazio():
    # Entre 3 e 3 só existe o ímpar 3
    assert generate_integers(3, 3) == []


def test_r1_filtro_paridade_inclui_par_no_limite_superior():
    # upper = 6 é par e deve ser incluído
    assert generate_integers(5, 6) == [6]


# ---------------------------------------------------------------------------
# R1 — Laço vazio (range sem elementos)
# ---------------------------------------------------------------------------

def test_r1_laco_vazio_quando_lower_maior_que_upper():
    # a=10, b=14: lower = max(2, 10) = 10, upper = min(8, 14) = 8 -> range vazio
    assert generate_integers(10, 14) == []


def test_r1_laco_vazio_quando_intervalo_fora_do_alcance_ate_8():
    # a=9, b=9: lower = 9, upper = 8 -> range vazio
    assert generate_integers(9, 9) == []


# ---------------------------------------------------------------------------
# R1 — Casos de igualdade e valores iguais
# ---------------------------------------------------------------------------

def test_r1_a_igual_b_par_retorna_lista_com_um_elemento():
    # a = b = 4: lower = 4, upper = 4 -> [4]
    assert generate_integers(4, 4) == [4]


def test_r1_a_igual_b_impar_retorna_vazio():
    assert generate_integers(5, 5) == []


def test_r1_a_igual_b_igual_a_2_limite_inferior():
    assert generate_integers(2, 2) == [2]


def test_r1_a_igual_b_igual_a_8_limite_superior():
    assert generate_integers(8, 8) == [8]


# ---------------------------------------------------------------------------
# R1 — Entradas fora do domínio (zero, negativos, grandes)
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_ambos():
    # lower = max(2, 0) = 2, upper = min(8, 0) = 0 -> range vazio
    assert generate_integers(0, 0) == []


def test_r1_entrada_negativa_ambos():
    # lower = max(2, -5) = 2, upper = min(8, -3) = -3 -> range vazio
    assert generate_integers(-5, -3) == []


def test_r1_entrada_negativa_com_intervalo_cruzando_zero():
    # lower = max(2, -4) = 2, upper = min(8, 4) = 4 -> [2, 4]
    assert generate_integers(-4, 4) == [2, 4]


def test_r1_entrada_grande_ambos_acima_de_8():
    # lower = max(2, 10) = 10, upper = min(8, 20) = 8 -> vazio
    assert generate_integers(10, 20) == []


def test_r1_entrada_grande_intervalo_cruzando_o_teto():
    # lower = 2, upper = min(8, 100) = 8 -> [2, 4, 6, 8]
    assert generate_integers(1, 100) == [2, 4, 6, 8]


# ---------------------------------------------------------------------------
# R1 — Tipo do retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_retorno_vazio_e_lista():
    assert isinstance(generate_integers(10, 14), list)


def test_r1_retorno_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in generate_integers(2, 8))


def test_r1_retorno_ordem_crescente():
    result = generate_integers(8, 2)
    assert result == sorted(result)


# ---------------------------------------------------------------------------
# R1 — Simetria (a, b) vs (b, a)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b", [
    (2, 8),
    (3, 6),
    (1, 4),
    (0, 10),
    (5, 5),
    (10, 14),
])
def test_r1_simetria_argumentos_trocados(a, b):
    assert generate_integers(a, b) == generate_integers(b, a)


# ---------------------------------------------------------------------------
# R1 — Tabela de valores fixos (regressão ampla)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b, esperado", [
    (1, 1, []),
    (2, 2, [2]),
    (2, 3, [2]),
    (3, 4, [4]),
    (2, 5, [2, 4]),
    (4, 7, [4, 6]),
    (2, 8, [2, 4, 6, 8]),
    (2, 9, [2, 4, 6, 8]),
    (7, 9, [8]),
    (8, 9, [8]),
    (9, 10, []),
])
def test_r1_tabela_valores_fixos(a, b, esperado):
    assert generate_integers(a, b) == esperado
