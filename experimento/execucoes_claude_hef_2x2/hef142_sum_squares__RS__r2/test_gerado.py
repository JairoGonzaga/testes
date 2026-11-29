import pytest
from alvo import sum_squares


# R1 — Quadrado para índices múltiplos de 3; cubo para múltiplos de 4 que não são múltiplos de 3;
# demais entradas inalteradas; retorna a soma de todas as entradas.


# ---------- Caso de borda: lista vazia ----------

def test_r1_lista_vazia_retorna_zero():
    assert sum_squares([]) == 0


# ---------- Exemplos da docstring ----------

def test_r1_exemplo_docstring_lista_1_2_3():
    # índices 0 (múltiplo de 3 -> 1^2=1), 1 (mantém 2), 2 (mantém 3) => 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_docstring_lista_negativos():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


# ---------- Um elemento: índice 0 (múltiplo de 3 e de 4) ----------

def test_r1_indice_0_usa_quadrado_nao_cubo():
    # 0 é múltiplo de 3 e de 4; a regra do quadrado tem precedência
    assert sum_squares([3]) == 9


def test_r1_indice_0_negativo_quadrado_positivo():
    assert sum_squares([-4]) == 16


def test_r1_indice_0_zero():
    assert sum_squares([0]) == 0


# ---------- Índices 1 e 2: mantidos sem alteração (not multiple of 3 or 4) ----------

def test_r1_indice_1_mantido_sem_alteracao():
    assert sum_squares([0, 7]) == 7


def test_r1_indice_2_mantido_sem_alteracao():
    assert sum_squares([0, 0, 7]) == 7


def test_r1_indices_1_e_2_mantidos_negativos():
    assert sum_squares([0, -3, -5]) == -8


# ---------- Índice 3: múltiplo de 3 -> quadrado (não cubo, mesmo sendo impar) ----------

def test_r1_indice_3_multiplo_de_3_usa_quadrado():
    # lst[3]=2 -> 2^2=4 (se fosse cubo seria 8)
    assert sum_squares([0, 0, 0, 2]) == 4


def test_r1_indice_3_negativo_quadrado():
    assert sum_squares([0, 0, 0, -2]) == 4


# ---------- Índice 4: múltiplo de 4 e não de 3 -> cubo ----------

def test_r1_indice_4_multiplo_de_4_usa_cubo():
    # índice 4: 4%3=1 (não múltiplo de 3), 4%4=0 -> cubo; 2^3=8
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_r1_indice_4_cubo_preserva_sinal_negativo():
    # (-2)^3 = -8
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_r1_indice_4_cubo_de_zero():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


# ---------- Índice 5: nem múltiplo de 3 nem de 4 -> mantido ----------

def test_r1_indice_5_mantido_sem_alteracao():
    # 5 não é múltiplo de 3 nem de 4 -> valor mantido (5, não 25 nem 125)
    assert sum_squares([0, 0, 0, 0, 0, 5]) == 5


# ---------- Índice 6: múltiplo de 3 (e não de 4) -> quadrado ----------

def test_r1_indice_6_multiplo_de_3_usa_quadrado_nao_cubo():
    # 6%3==0 -> quadrado; 3^2=9 (cubo seria 27)
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


# ---------- Índice 8: múltiplo de 4 e não de 3 -> cubo ----------

def test_r1_indice_8_multiplo_de_4_usa_cubo():
    # 8%3=2 (não é múltiplo de 3), 8%4=0 -> cubo; 2^3=8
    lst = [0] * 8 + [2]
    assert sum_squares(lst) == 8


# ---------- Índice 9: múltiplo de 3 e de 4 não é o caso (9%4=1) -> quadrado ----------

def test_r1_indice_9_multiplo_de_3_quadrado():
    lst = [0] * 9 + [2]
    assert sum_squares(lst) == 4


# ---------- Índice 12: múltiplo de 3 e de 4 -> quadrado (precedência do ramo de 3) ----------

def test_r1_indice_12_multiplo_de_3_e_4_usa_quadrado():
    # 12 é múltiplo de 3 e de 4: ramo do quadrado vence; 2^2=4 (cubo seria 8)
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4


def test_r1_indice_12_negativo_quadrado():
    lst = [0] * 12 + [-3]
    assert sum_squares(lst) == 9


# ---------- Combinação completa de índices até 12 ----------

def test_r1_combinacao_indices_0_a_12():
    # índices: 0(q),1(m),2(m),3(q),4(c),5(m),6(q),7(m),8(c),9(q),10(m),11(m),12(q)
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    esperado = (1**2) + 2 + 3 + (4**2) + (5**3) + 6 + (7**2) + 8 + (9**3) \
               + (10**2) + 11 + 12 + (13**2)
    assert sum_squares(lst) == esperado
    assert sum_squares(lst) == 1 + 2 + 3 + 16 + 125 + 6 + 49 + 8 + 729 + 100 + 11 + 12 + 169


# ---------- Valores mistos e zeros ----------

def test_r1_todos_zeros_retorna_zero():
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0]) == 0


def test_r1_lista_so_com_um_negativo_no_indice_0():
    assert sum_squares([-10]) == 100


def test_r1_lista_mista_sinais_indices_3_e_4():
    # índice 3 (quadrado): (-2)^2=4 ; índice 4 (cubo): (-3)^3=-27 ; soma=-23
    assert sum_squares([0, 0, 0, -2, -3]) == -23


# ---------- Tipos de retorno ----------

def test_r1_retorno_e_inteiro_para_entrada_inteira():
    assert isinstance(sum_squares([1, 2, 3]), int)


def test_r1_retorno_zero_e_inteiro_para_lista_vazia():
    resultado = sum_squares([])
    assert resultado == 0
    assert isinstance(resultado, int)


# ---------- Entradas inválidas (comportamento atual: não tratado explicitamente) ----------

def test_r1_entrada_nao_iteravel_levanta_typeerror():
    # len() de int levanta TypeError
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    # índice 0 -> "a" ** 2 levanta TypeError
    with pytest.raises(TypeError):
        sum_squares(["a"])
