import pytest
from alvo import generate_integers


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_ordem_crescente():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_ordem_invertida_produz_mesmo_resultado():
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_sem_pares_no_intervalo():
    assert generate_integers(10, 14) == []


# ---------------------------------------------------------------------------
# R1 - Caminho: lower = max(2, min(a, b)) -> ramo em que min(a, b) < 2
# ---------------------------------------------------------------------------

def test_r1_lower_clampeado_em_2_quando_min_menor_que_2():
    # min(a, b) = 0 -> lower = 2
    assert generate_integers(0, 4) == [2, 4]


def test_r1_lower_clampeado_em_2_quando_min_igual_a_1():
    # min(a, b) = 1 -> lower = 2
    assert generate_integers(1, 6) == [2, 4, 6]


def test_r1_lower_exatamente_2_nao_e_alterado():
    # min(a, b) = 2 -> lower = 2 (limite)
    assert generate_integers(2, 4) == [2, 4]


def test_r1_lower_acima_de_2_usa_min_de_a_b():
    # min(a, b) = 3 -> lower = 3, primeiro par é 4
    assert generate_integers(3, 6) == [4, 6]


def test_r1_lower_igual_a_min_quando_a_maior_que_b():
    # a > b: min(a, b) é b
    assert generate_integers(6, 3) == [4, 6]


# ---------------------------------------------------------------------------
# R1 - Caminho: upper = min(8, max(a, b)) -> ramo em que max(a, b) > 8
# ---------------------------------------------------------------------------

def test_r1_upper_clampeado_em_8_quando_max_maior_que_8():
    # max(a, b) = 10 -> upper = 8
    assert generate_integers(2, 10) == [2, 4, 6, 8]


def test_r1_upper_clampeado_em_8_quando_max_igual_a_9():
    # max(a, b) = 9 -> upper = 8
    assert generate_integers(2, 9) == [2, 4, 6, 8]


def test_r1_upper_exatamente_8_nao_e_alterado():
    # max(a, b) = 8 -> upper = 8 (limite)
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_upper_abaixo_de_8_usa_max_de_a_b():
    # max(a, b) = 7 -> upper = 7
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_upper_usa_max_quando_a_maior_que_b():
    assert generate_integers(7, 2) == [2, 4, 6]


# ---------------------------------------------------------------------------
# R1 - Caminho: filtro i % 2 == 0 (pares vs. ímpares)
# ---------------------------------------------------------------------------

def test_r1_filtro_descarta_impares():
    assert generate_integers(3, 3) == []


def test_r1_filtro_mantem_unico_par():
    assert generate_integers(4, 4) == [4]


def test_r1_filtro_mantem_par_no_limite_inferior_clampeado():
    # lower clampeado em 2, que é par
    assert generate_integers(1, 2) == [2]


def test_r1_filtro_mantem_par_no_limite_superior_clampeado():
    # upper clampeado em 8, que é par
    assert generate_integers(8, 20) == [8]


# ---------------------------------------------------------------------------
# R1 - Caminho: laço range(lower, upper + 1) (intervalo vazio e inclusivo)
# ---------------------------------------------------------------------------

def test_r1_intervalo_inclusivo_nos_dois_extremos_pares():
    assert generate_integers(2, 6) == [2, 4, 6]


def test_r1_intervalo_de_um_unico_elemento_par():
    assert generate_integers(6, 6) == [6]


def test_r1_intervalo_de_um_unico_elemento_impar():
    assert generate_integers(5, 5) == []


def test_r1_lower_maior_que_upper_retorna_lista_vazia():
    # ex.: a = b = 9 -> lower = 2, upper = 8 -> ok; forçar lower > upper:
    # a = 9, b = 9 -> upper = min(8, 9) = 8, lower = max(2, 9) = 9 > 8
    assert generate_integers(9, 9) == []


def test_r1_ambos_acima_de_8_retorna_lista_vazia():
    assert generate_integers(10, 14) == []


def test_r1_ambos_abaixo_de_2_retorna_pares_de_2_ate_upper():
    # a = b = 0 -> lower = 2, upper = min(8, 0) = 0 -> range vazio
    assert generate_integers(0, 0) == []


def test_r1_intervalo_completo_de_1_a_8():
    assert generate_integers(1, 8) == [2, 4, 6, 8]


def test_r1_intervalo_completo_de_1_a_10():
    assert generate_integers(1, 10) == [2, 4, 6, 8]


# ---------------------------------------------------------------------------
# R1 - Simetria: generate_integers(a, b) == generate_integers(b, a)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b", [(2, 8), (1, 10), (3, 7), (0, 5), (9, 9), (4, 4)])
def test_r1_simetria_entre_argumentos(a, b):
    assert generate_integers(a, b) == generate_integers(b, a)


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno e ordenação
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_resultado_em_ordem_crescente():
    resultado = generate_integers(8, 2)
    assert resultado == sorted(resultado)


def test_r1_todos_os_elementos_sao_pares():
    resultado = generate_integers(1, 20)
    assert all(x % 2 == 0 for x in resultado)


def test_r1_todos_os_elementos_estao_entre_2_e_8():
    resultado = generate_integers(-5, 50)
    assert all(2 <= x <= 8 for x in resultado)


# ---------------------------------------------------------------------------
# R1 - Entradas com valores negativos (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_negativos_sao_clampeados_em_2():
    assert generate_integers(-10, -2) == []


def test_r1_negativo_com_positivo_usa_clamp_inferior():
    assert generate_integers(-3, 6) == [2, 4, 6]


# ---------------------------------------------------------------------------
# R1 - Entradas de tipo não inteiro (comportamento atual do código)
# ---------------------------------------------------------------------------



def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        generate_integers(None, 8)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        generate_integers("2", 8)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import generate_integers


def test_r1_upper_nao_depende_do_minimo_quando_ambos_acima_de_8():
    # Original: upper = min(8, 14) = 8 -> [8]
    # Mutante: upper = max(2, min(10, 14)) = 14 -> [8, 10, 12, 14]
    assert generate_integers(10, 14) != [8, 10, 12, 14]
    assert generate_integers(10, 14) == []


def test_r1_upper_limitado_em_8_com_a_menor_que_b_acima_de_8():
    # Original: upper = min(8, max(9, 16)) = 8 -> lower = 9 > 8 -> []
    assert generate_integers(9, 16) == []


def test_r1_upper_limitado_em_8_com_intervalo_amplo_acima_de_8():
    # Original: lower = 2, upper = min(8, 20) = 8 -> [2, 4, 6, 8]
    assert generate_integers(2, 20) == [2, 4, 6, 8]


def test_r1_upper_limitado_em_8_com_a_maior_que_b_acima_de_8():
    # Original: upper = min(8, max(20, 2)) = 8 -> [2, 4, 6, 8]
    assert generate_integers(20, 2) == [2, 4, 6, 8]


def test_r1_upper_limitado_em_8_quando_ambos_ultrapassam_limite_superior():
    # Original: upper = min(8, 12) = 8 -> lower = max(2, 10) = 10 > 8 -> []
    assert generate_integers(10, 12) == []


def test_r1_upper_limitado_em_8_quando_a_fica_abaixo_e_b_acima():
    # Original: lower = max(2, 5) = 5, upper = min(8, 11) = 8 -> [6, 8]
    assert generate_integers(5, 11) == [6, 8]


def test_r1_upper_limitado_em_8_mesmo_com_max_muito_grande():
    # Original: upper = min(8, 1000) = 8 -> [2, 4, 6, 8]
    assert generate_integers(1, 1000) == [2, 4, 6, 8]


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import generate_integers


def test_r1_teto_8_quando_max_ultrapassa_8_e_min_esta_no_meio():
    # Original: lower = 2, upper = min(8, 14) = 8 -> [2, 4, 6, 8]
    # Mutante:  upper = max(2, min(3, 14)) = 3 -> [2]
    assert generate_integers(3, 14) == [4, 6, 8]


def test_r1_teto_8_quando_min_e_par_pequeno_e_max_grande():
    # Original: lower = 2, upper = min(8, 20) = 8 -> [2, 4, 6, 8]
    # Mutante:  upper = max(2, min(4, 20)) = 4 -> [2, 4]
    assert generate_integers(4, 20) == [4, 6, 8]


def test_r1_teto_8_quando_a_maior_e_muito_grande_e_b_pequeno():
    # Original: lower = 2, upper = min(8, 50) = 8 -> [2, 4, 6, 8]
    # Mutante:  upper = max(2, min(2, 50)) = 2 -> [2]
    assert generate_integers(50, 2) == [2, 4, 6, 8]


def test_r1_teto_8_com_min_acima_de_8_nao_esvazia_lista():
    # Original: lower = max(2, 9) = 9 > upper = 8 -> []
    # Mutante:  upper = max(2, min(9, 12)) = 9 -> [] (lower = 9, upper = 9, impar)
    # Caso que distingue: min = 6, max = 12
    # Original: lower = 6, upper = min(8, 12) = 8 -> [6, 8]
    # Mutante:  upper = max(2, min(6, 12)) = 6 -> [6]
    assert generate_integers(6, 12) == [6, 8]


def test_r1_teto_8_com_min_par_e_max_muito_acima():
    # Original: lower = 6, upper = min(8, 30) = 8 -> [6, 8]
    # Mutante:  upper = max(2, min(6, 30)) = 6 -> [6]
    assert generate_integers(30, 6) == [6, 8]


def test_r1_teto_8_quando_piso_2_seria_ativado_pelo_mutante():
    # Original: lower = 2, upper = min(8, 1) ... usa max(a, b) = 1 -> upper = 1 -> []
    # Mutante:  upper = max(2, min(1, 1)) = 2 -> [2]
    assert generate_integers(1, 1) == []
