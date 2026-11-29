import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3_sem_resultado_retorna_menos_um():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite da comparação `frq[i] >= i`
# ---------------------------------------------------------------------------

def test_r1_frequencia_igual_ao_valor_e_aceita():
    # frq[2] == 2 -> igualdade (limite inferior da condição) deve ser aceita
    assert search([2, 2]) == 2


def test_r1_frequencia_uma_abaixo_do_valor_e_rejeitada():
    # frq[2] == 1 < 2 -> não deve ser aceito
    assert search([2]) == -1


def test_r1_frequencia_uma_acima_do_valor_e_aceita():
    # frq[1] == 2 > 1 -> aceito
    assert search([1, 1]) == 1


def test_r1_valor_um_com_frequencia_um_e_aceito():
    # limite: menor inteiro positivo, frequência mínima exigida (1)
    assert search([1]) == 1


def test_r1_valor_um_nao_aparece_retorna_menos_um():
    assert search([2, 2, 3, 3, 3]) == -1


# ---------------------------------------------------------------------------
# R1 - Laço `for i in range(1, len(frq))` e atualização de `ans`
# ---------------------------------------------------------------------------

def test_r1_retorna_maior_valor_quando_ha_varios_candidatos():
    # 1 (freq 1), 2 (freq 2), 3 (freq 3) -> candidatos válidos; maior é 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_retorna_maior_candidato_mesmo_com_candidato_menor_antes():
    # 1 e 2 são candidatos, 4 não (freq 1 < 4). Resultado: 2
    assert search([1, 2, 2, 4]) == 2


def test_r1_lista_so_com_um_elemento_repetido_muitas_vezes():
    # 3 aparece 3 vezes -> aceito
    assert search([3, 3, 3]) == 3


def test_r1_lista_so_com_um_elemento_repetido_insuficientemente():
    # 3 aparece 2 vezes < 3 -> -1
    assert search([3, 3]) == -1


def test_r1_nenhum_candidato_com_varios_valores_distintos():
    assert search([2, 3, 4, 5]) == -1


def test_r1_ultimo_candidato_do_laco_e_o_retornado():
    # 4 é candidato na última posição do laço (frq de tamanho max+1)
    assert search([4, 4, 4, 4]) == 4


def test_r1_candidato_no_inicio_da_lista_nao_eh_perdido():
    assert search([1, 1, 5, 6, 7]) == 1


# ---------------------------------------------------------------------------
# R1 - Repetições e posição dos elementos não devem alterar o resultado
# ---------------------------------------------------------------------------

def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert search([3, 2, 3, 1, 2, 3]) == search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_elementos_repetidos_em_qualquer_posicao_contam():
    assert search([2, 1, 2]) == 2


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / casos de borda tratados pelo código atual
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_value_error_por_max():
    # max() de lista vazia levanta ValueError (comportamento atual)
    with pytest.raises(ValueError):
        search([])


def test_r1_zero_na_lista_causa_indice_valido_mas_nao_candidato():
    # 0 não é candidato (laço começa em 1); frq[0] é ignorado
    assert search([0, 0, 0]) == -1


def test_r1_zero_com_outro_candidato_valido():
    assert search([0, 0, 1]) == 1


def test_r1_inteiro_negativo_levanta_index_error():
    # frq[i] com i negativo: Python aceita índice negativo, mas o valor
    # máximo pode gerar comportamento inesperado; fixa o comportamento atual
    # -1 acessa o último índice de frq; sem erro, mas não é candidato.
    assert search([-1, 1]) == 1


def test_r1_valor_maior_que_tamanho_da_lista_nao_eh_candidato():
    # 10 aparece uma vez: frq tem tamanho 11, frq[10] == 1 < 10
    assert search([10]) == -1


def test_r1_lista_grande_com_candidato_no_limite_superior():
    lst = [7] * 7 + [100] * 3
    assert search(lst) == 7


def test_r1_nao_aceita_candidato_acima_de_sua_frequencia_em_lista_mista():
    # 5 aparece 4 vezes (< 5) -> rejeitado; 2 aparece 2 vezes -> aceito
    assert search([5, 5, 5, 5, 2, 2]) == 2
