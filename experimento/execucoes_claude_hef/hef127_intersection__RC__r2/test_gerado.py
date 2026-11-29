import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_intervalos_se_tocam_em_um_ponto():
    # intersecao = (2, 2), comprimento 0 -> nao primo
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_exemplo_docstring_intervalos_com_negativos_intersecao_zero():
    # intersecao = (0, 1), comprimento 1 -> nao primo
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_exemplo_docstring_intervalos_negativos_comprimento_primo():
    # intersecao = (-3, -1), comprimento 2 -> primo
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_exemplo_docstring_intersecao_comprimento_um_nao_primo():
    # intersecao = (2, 3), comprimento 1 -> nao primo
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho: comprimento primo -> "YES" (is_prime retorna True)
# ---------------------------------------------------------------------------

def test_r1_comprimento_2_primo_retorna_yes():
    # comprimento 2 -> is_prime(2) == True (ramo num == 2)
    assert intersection((0, 2), (0, 5)) == "YES"


def test_r1_comprimento_3_primo_retorna_yes():
    # comprimento 3 -> percorre o laco range(2, 3) sem divisor -> True
    assert intersection((0, 3), (0, 10)) == "YES"


def test_r1_comprimento_5_primo_retorna_yes():
    assert intersection((1, 6), (0, 10)) == "YES"


def test_r1_comprimento_7_primo_retorna_yes():
    assert intersection((0, 7), (-2, 20)) == "YES"


def test_r1_comprimento_primo_grande_retorna_yes():
    # 97 e primo
    assert intersection((0, 97), (-100, 200)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Caminho: comprimento nao primo -> "NO"
# ---------------------------------------------------------------------------

def test_r1_comprimento_4_composto_retorna_no():
    # is_prime(4): 4 % 2 == 0 -> False
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_comprimento_6_composto_retorna_no():
    assert intersection((0, 6), (0, 10)) == "NO"


def test_r1_comprimento_9_composto_retorna_no():
    # 9 % 3 == 0 -> False
    assert intersection((0, 9), (0, 10)) == "NO"


def test_r1_comprimento_15_composto_retorna_no():
    assert intersection((0, 15), (0, 20)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Valores-limite de is_prime: 0 e 1 nao sao primos (ramo num == 1 or 0)
# ---------------------------------------------------------------------------

def test_r1_comprimento_1_nao_primo_retorna_no():
    # is_prime(1) == False
    assert intersection((0, 1), (0, 10)) == "NO"


def test_r1_comprimento_zero_intervalos_se_tocam_retorna_no():
    # length == 0 -> condicao length > 0 falha -> "NO"
    assert intersection((0, 1), (1, 2)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho: intervalos nao se intersectam -> "NO" (length negativo)
# ---------------------------------------------------------------------------

def test_r1_intervalos_disjuntos_a_esquerda_retorna_no():
    assert intersection((0, 2), (5, 10)) == "NO"


def test_r1_intervalos_disjuntos_a_direita_retorna_no():
    assert intersection((5, 10), (0, 2)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retorna_no():
    assert intersection((-10, -8), (-5, -1)) == "NO"


def test_r1_intervalos_disjuntos_comprimento_primo_potencial_retorna_no():
    # Mesmo que o "comprimento" fosse primo em modulo, length negativo -> "NO"
    assert intersection((0, 2), (10, 13)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparacao length > 0
# ---------------------------------------------------------------------------

def test_r1_limite_length_exatamente_zero_retorna_no():
    assert intersection((0, 5), (5, 8)) == "NO"


def test_r1_limite_length_exatamente_um_passa_para_is_prime():
    # length = 1 e > 0, mas is_prime(1) == False
    assert intersection((0, 5), (4, 8)) == "NO"


def test_r1_limite_length_exatamente_dois_passa_para_is_prime():
    # length = 2 > 0 e is_prime(2) == True
    assert intersection((0, 5), (3, 8)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Ordem dos argumentos e simetria (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_intersecao_simetrica_mesmo_resultado_trocando_intervalos():
    assert intersection((-3, -1), (-5, 5)) == intersection((-5, 5), (-3, -1))


def test_r1_intersecao_simetrica_resultado_no():
    assert intersection((0, 4), (0, 10)) == intersection((0, 10), (0, 4))


def test_r1_intervalos_identicos_comprimento_primo_retorna_yes():
    # Intervalos identicos (2, 5): length = 3 -> primo
    assert intersection((2, 5), (2, 5)) == "YES"


def test_r1_intervalos_identicos_comprimento_composto_retorna_no():
    # Intervalos identicos (0, 4): length = 4 -> composto
    assert intersection((0, 4), (0, 4)) == "NO"


def test_r1_intervalo_contido_no_outro_usa_comprimento_do_menor():
    # intersecao = (2, 5), length = 3 -> primo
    assert intersection((2, 5), (0, 10)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Valores negativos e mistos
# ---------------------------------------------------------------------------

def test_r1_intersecao_atravessa_zero_comprimento_primo():
    # intersecao = (-1, 2), length = 3 -> primo
    assert intersection((-3, 2), (-1, 10)) == "YES"


def test_r1_intersecao_totalmente_negativa_comprimento_composto():
    # intersecao = (-10, -6), length = 4 -> composto
    assert intersection((-10, -6), (-12, -4)) == "NO"


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# Mutacao linha 26 (num == 2 -> num == 3): exercitar is_prime(2) e is_prime(3)
# diretamente pelos comprimentos das intersecoes.
# ---------------------------------------------------------------------------

def test_r1_limite_comprimento_2_exato_primo_retorna_yes_mesmo_com_intervalos_negativos():
    # intersecao = (-4, -2), length = 2 -> is_prime(2) == True
    assert intersection((-5, -2), (-4, 0)) == "YES"


def test_r1_limite_comprimento_3_exato_primo_retorna_yes_com_intervalos_negativos():
    # intersecao = (-4, -1), length = 3 -> is_prime(3) == True
    assert intersection((-5, -1), (-4, 0)) == "YES"


def test_r1_limite_comprimento_2_e_3_ambos_primos_retornam_yes():
    assert intersection((0, 2), (0, 9)) == "YES"
    assert intersection((0, 3), (0, 9)) == "YES"


def test_r1_limite_comprimento_4_composto_retorna_no_apos_ramo_dois():
    # length = 4: is_prime(4) passa por num == 2? nao; 4 % 2 == 0 -> False
    assert intersection((0, 4), (0, 9)) == "NO"


# ---------------------------------------------------------------------------
# Mutacao linha 36 (num == 1 -> num == 0 no ramo que rejeita 0 e 1):
# is_prime(1) deve continuar False, e o comprimento 1 deve retornar "NO".
# ---------------------------------------------------------------------------

def test_r1_comprimento_1_nao_primo_retorna_no_intervalos_negativos():
    # intersecao = (-2, -1), length = 1 -> is_prime(1) == False -> "NO"
    assert intersection((-3, -1), (-2, 0)) == "NO"


def test_r1_comprimento_1_nao_primo_retorna_no_intervalos_positivos():
    # intersecao = (5, 6), length = 1 -> "NO"
    assert intersection((0, 6), (5, 10)) == "NO"


def test_r1_comprimento_1_nao_primo_nao_depende_da_posicao():
    assert intersection((-100, -99), (-100, 0)) == "NO"


# ---------------------------------------------------------------------------
# Mutacao linha 36 (> -> >=): comprimento zero deve continuar "NO" e nao
# deve chegar a is_prime como valor valido.
# ---------------------------------------------------------------------------

def test_r1_comprimento_zero_nao_intersecta_retorna_no_negativos():
    # intersecao = (-1, -1), length = 0 -> "NO"
    assert intersection((-3, -1), (-1, 5)) == "NO"


def test_r1_comprimento_zero_nao_intersecta_retorna_no_positivos():
    assert intersection((10, 20), (20, 30)) == "NO"


def test_r1_comprimento_zero_mesmo_intervalo_degenerado_retorna_no():
    # (3, 3) e (3, 3): intersecao (3, 3), length = 0 -> "NO"
    assert intersection((3, 3), (3, 3)) == "NO"


def test_r1_comprimento_negativo_pequeno_retorna_no():
    # length = -1 -> "NO"
    assert intersection((0, 1), (2, 5)) == "NO"
