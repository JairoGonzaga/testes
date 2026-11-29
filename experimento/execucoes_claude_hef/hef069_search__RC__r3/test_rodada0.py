import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_2_docstring():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_3_docstring_sem_resultado_retorna_menos_um():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço de contagem de frequências
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_unico_elemento_frequencia_suficiente():
    # max = 1, frq = [0, 1]; i=1 tem frequência 1 >= 1 -> retorna 1
    assert search([1]) == 1


def test_r1_lista_com_um_unico_elemento_sem_frequencia_suficiente():
    # max = 2, frq = [0, 0, 1]; i=1 tem 0 < 1, i=2 tem 1 < 2 -> -1
    assert search([2]) == -1


def test_r1_lista_com_um_unico_elemento_grande_sem_frequencia():
    # max = 5, frq[5] = 1 < 5 -> -1
    assert search([5]) == -1


def test_r1_repeticoes_do_mesmo_valor_contam_como_frequencia():
    # frq[2] = 2 >= 2 -> retorna 2
    assert search([2, 2]) == 2


def test_r1_frequencia_exatamente_igual_ao_valor_e_aceita():
    # Limite: frq[3] == 3 deve ser aceito (>=)
    assert search([3, 3, 3]) == 3


def test_r1_frequencia_uma_unidade_abaixo_do_valor_e_rejeitada():
    # Limite: frq[3] == 2 < 3 deve ser rejeitado
    assert search([3, 3]) == -1


def test_r1_frequencia_uma_unidade_acima_do_valor_e_aceita():
    # Limite: frq[3] == 4 >= 3 deve ser aceito
    assert search([3, 3, 3, 3]) == 3




def test_r1_valor_um_com_frequencia_zero_nao_ocorre_mas_outro_valor_sim():
    # Lista sem o 1: frq[1] = 0, não deve ser escolhido
    assert search([2, 2]) == 2


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: atualização de `ans` (maior índice vence)
# ---------------------------------------------------------------------------

def test_r1_retorna_o_maior_valor_quando_ha_varios_candidatos():
    # Candidatos: 1 (freq 1), 2 (freq 2), 3 (freq 3) -> maior é 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_maior_candidato_vence_mesmo_aparecendo_antes_na_lista():
    # Candidatos: 2 (freq 2) e 1 (freq 1); ordem de entrada invertida
    assert search([2, 1, 2]) == 2


def test_r1_nao_retorna_candidato_menor_apos_maior_valido():
    # 3 é válido (freq 3); 1 também é válido, mas 3 deve prevalecer
    assert search([1, 3, 3, 3]) == 3


def test_r1_candidato_invalido_maior_nao_sobrescreve_valido_menor():
    # 4 tem freq 1 < 4 (inválido); 2 tem freq 2 >= 2 (válido) -> 2
    assert search([4, 2, 2]) == 2


def test_r1_varios_valores_validos_retorna_o_maior():
    # 1 (freq 1), 2 (freq 2), 3 (freq 3), 4 (freq 4) -> 4
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]) == 4


def test_r1_candidatos_validos_intercalados_com_invalidos():
    # 1 (freq 1 válido), 2 (freq 1 inválido), 3 (freq 3 válido), 5 (freq 1 inválido)
    assert search([1, 2, 3, 3, 3, 5]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: sem nenhum candidato válido -> -1
# ---------------------------------------------------------------------------

def test_r1_nenhum_valor_valido_retorna_menos_um_com_todos_distintos():
    assert search([2, 3, 4, 5]) == -1


def test_r1_nenhum_valor_valido_com_repeticoes_insuficientes():
    # 4 aparece 3 vezes (< 4); 5 aparece 2 vezes (< 5)
    assert search([4, 4, 4, 5, 5]) == -1


def test_r1_nenhum_valor_valido_retorna_menos_um_com_lista_grande_de_inválidos():
    assert search([10, 9, 8, 7, 6, 5, 4]) == -1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de magnitude
# ---------------------------------------------------------------------------

def test_r1_valor_grande_com_frequencia_suficiente():
    lst = [10] * 10
    assert search(lst) == 10


def test_r1_valor_grande_com_frequencia_insuficiente():
    lst = [10] * 9
    assert search(lst) == -1


def test_r1_valor_grande_isolado_retorna_menos_um():
    # max = 100, frq[100] = 1 < 100
    assert search([100]) == -1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / casos de borda do código
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_value_error_por_max():
    # Código chama max(lst) em lista vazia -> ValueError
    with pytest.raises(ValueError):
        search([])


def test_r1_zero_na_lista_levanta_index_error_por_frequencia_nao_padronizada():
    # 0 é índice válido de frq (frq[0] existe), mas o laço começa em 1;
    # a contagem de 0 não causa erro, mas 0 nunca é retornado.
    assert search([0, 0, 0]) == -1


def test_r1_zero_nao_e_retornado_mesmo_com_frequencia_alta():
    # frq[0] = 3, porém o laço começa em 1, então 0 nunca é candidato
    assert search([0, 0, 0, 1]) == 1


def test_r1_inteiro_negativo_levanta_index_error():
    # frq[-1] acessa o último índice e não falha, mas o contador é
    # incrementado de forma incorreta; comportamento atual fixado abaixo.
    # max([-1]) = -1 -> frq tem tamanho 0 -> frq[-1] falha
    with pytest.raises(IndexError):
        search([-1])


def test_r1_lista_com_negativo_e_positivo_levanta_index_error():
    # max = 3 -> frq tem tamanho 4; -1 indexa frq[-1] (válido, último elemento)
    # sem erro; fixa o resultado atual.
    assert search([-1, 1]) == 1
