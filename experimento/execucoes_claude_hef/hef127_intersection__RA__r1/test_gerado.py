import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_exemplo_intervalos_adjacentes_comprimento_zero_retorna_no():
    # Intersecção (2, 2): comprimento 0 -> NO
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_exemplo_intersecao_comprimento_1_retorna_no():
    # Intersecção (0, 1): comprimento 1, não é primo -> NO
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_exemplo_intersecao_comprimento_2_retorna_yes():
    # Intersecção (-3, -1): comprimento 2, primo -> YES
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_exemplo_docstring_intervalos_1_3_e_2_4_retorna_no():
    # Intersecção (2, 3): comprimento 1, não é primo -> NO
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho: intervalos não se intersectam (length <= 0) -> NO
# ---------------------------------------------------------------------------

def test_r1_intervalos_disjuntos_a_esquerda_retorna_no():
    assert intersection((1, 2), (5, 8)) == "NO"


def test_r1_intervalos_disjuntos_a_direita_retorna_no():
    assert intersection((5, 8), (1, 2)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retorna_no():
    assert intersection((-10, -8), (-3, -1)) == "NO"


def test_r1_intervalos_disjuntos_com_comprimento_primo_potencial_retorna_no():
    # r - l = -2 (não positivo), não deve ser considerado mesmo sendo "primo" em módulo
    assert intersection((5, 6), (1, 2)) == "NO"


def test_r1_intervalo_contido_em_outro_com_comprimento_primo_retorna_yes():
    # Intersecção = (2, 4), comprimento 2 -> YES
    assert intersection((2, 4), (0, 10)) == "YES"


def test_r1_intervalos_identicos_comprimento_zero_retorna_no():
    # Intersecção (3, 3): comprimento 0 -> NO
    assert intersection((3, 3), (3, 3)) == "NO"


def test_r1_intervalos_identicos_comprimento_primo_retorna_yes():
    # Intersecção (1, 4): comprimento 3, primo -> YES
    assert intersection((1, 4), (1, 4)) == "YES"


def test_r1_intervalos_identicos_comprimento_composto_retorna_no():
    # Intersecção (0, 4): comprimento 4, não primo -> NO
    assert intersection((0, 4), (0, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Fronteira de length > 0 (length == 0 vs length == 1)
# ---------------------------------------------------------------------------

def test_r1_comprimento_exatamente_zero_retorna_no():
    assert intersection((0, 2), (2, 5)) == "NO"


def test_r1_comprimento_exatamente_um_retorna_no():
    # is_prime(1) == False
    assert intersection((0, 3), (2, 5)) == "NO"


def test_r1_comprimento_negativo_retorna_no():
    assert intersection((0, 1), (5, 9)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho is_prime: num == 0 e num == 1 (False)
# ---------------------------------------------------------------------------

def test_r1_is_prime_zero_via_length_zero_retorna_no():
    # length == 0 e a condição length > 0 já falha; cobre o ramo de num == 0
    assert intersection((1, 1), (1, 5)) == "NO"


def test_r1_is_prime_um_via_length_um_retorna_no():
    assert intersection((1, 2), (1, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho is_prime: num == 2 (True, caso especial)
# ---------------------------------------------------------------------------

def test_r1_is_prime_dois_retorna_yes():
    assert intersection((0, 2), (0, 10)) == "YES"


def test_r1_is_prime_dois_com_intervalos_invertidos_retorna_yes():
    assert intersection((0, 10), (0, 2)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Caminho is_prime: laço range(2, num) com divisor encontrado (False)
# ---------------------------------------------------------------------------

def test_r1_is_prime_tres_retorna_yes():
    # Laço range(2, 3) não encontra divisor -> True
    assert intersection((0, 3), (0, 10)) == "YES"


def test_r1_is_prime_quatro_retorna_no():
    # 4 % 2 == 0 -> False
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_is_prime_nove_retorna_no():
    # 9 % 3 == 0 -> False
    assert intersection((0, 9), (0, 10)) == "NO"


def test_r1_is_prime_quadrado_de_primo_retorna_no():
    # 25 % 5 == 0 -> False
    assert intersection((0, 25), (0, 30)) == "NO"


def test_r1_is_prime_cinco_retorna_yes():
    # 5 não tem divisor em range(2, 5) -> True
    assert intersection((0, 5), (0, 10)) == "YES"


def test_r1_is_prime_sete_retorna_yes():
    assert intersection((0, 7), (0, 10)) == "YES"


def test_r1_is_prime_onze_retorna_yes():
    assert intersection((0, 11), (0, 20)) == "YES"


def test_r1_is_prime_treze_retorna_yes():
    assert intersection((0, 13), (0, 20)) == "YES"


def test_r1_is_prime_dezessete_retorna_yes():
    assert intersection((0, 17), (0, 20)) == "YES"


def test_r1_is_prime_dezenove_retorna_yes():
    assert intersection((0, 19), (0, 20)) == "YES"


def test_r1_is_prime_composto_par_grande_retorna_no():
    # 20 % 2 == 0 -> False
    assert intersection((0, 20), (0, 30)) == "NO"


def test_r1_is_prime_composto_impar_fator_medio_retorna_no():
    # 21 % 3 == 0 -> False
    assert intersection((0, 21), (0, 30)) == "NO"


def test_r1_is_prime_composto_fator_no_fim_do_laco_retorna_no():
    # 49 % 7 == 0 -> False (divisor perto do limite de sqrt)
    assert intersection((0, 49), (0, 50)) == "NO"


def test_r1_is_prime_primo_grande_retorna_yes():
    # 97 é primo
    assert intersection((0, 97), (0, 100)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Uso de max/min nas bordas (lado esquerdo e direito)
# ---------------------------------------------------------------------------

def test_r1_max_esquerdo_vem_do_segundo_intervalo():
    # l = max(0, 3) = 3, r = min(10, 6) = 6 -> comprimento 3 -> YES
    assert intersection((0, 10), (3, 6)) == "YES"


def test_r1_min_direito_vem_do_primeiro_intervalo():
    # l = max(0, 1) = 1, r = min(4, 10) = 4 -> comprimento 3 -> YES
    assert intersection((0, 4), (1, 10)) == "YES"


def test_r1_intervalo_a_esquerda_comeca_depois_do_fim_do_outro():
    # l = 5, r = 3 -> comprimento -2 -> NO
    assert intersection((0, 3), (5, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Entradas com inteiros grandes e negativos
# ---------------------------------------------------------------------------

def test_r1_intervalos_com_negativos_comprimento_primo_retorna_yes():
    # Intersecção (-2, 1): comprimento 3 -> YES
    assert intersection((-5, 1), (-2, 4)) == "YES"


def test_r1_intervalos_com_grandes_valores_comprimento_primo_retorna_yes():
    assert intersection((1000, 1005), (1002, 2000)) == "YES"


def test_r1_intervalos_com_grandes_valores_comprimento_composto_retorna_no():
    assert intersection((1000, 1004), (1000, 2000)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora da especificação (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_intervalo_invertido_comprimento_negativo_retorna_no():
    # start > end no primeiro intervalo: l e r produzem comprimento negativo
    assert intersection((5, 1), (0, 10)) == "NO"


def test_r1_ambos_intervalos_invertidos_retorna_no():
    assert intersection((5, 1), (9, 2)) == "NO"


def test_r1_tuplas_de_tamanho_diferente_levantam_index_error():
    with pytest.raises(IndexError):
        intersection((1,), (0, 5))


def test_r1_intervalo_vazio_levanta_index_error():
    with pytest.raises(IndexError):
        intersection((), (0, 5))


def test_r1_none_como_intervalo_levanta_type_error():
    with pytest.raises(TypeError):
        intersection(None, (0, 5))


def test_r1_valores_float_comprimento_inteiro_primo_retorna_yes():
    # r - l = 3.0 -> is_prime(3.0): range(2, 3.0) levanta TypeError
    with pytest.raises(TypeError):
        intersection((0.0, 3.0), (0.0, 10.0))


def test_r1_valores_string_levanta_type_error():
    with pytest.raises(TypeError):
        intersection(("a", "b"), ("c", "d"))
