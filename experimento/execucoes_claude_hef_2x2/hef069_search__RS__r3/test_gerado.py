import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 — Caminho: nenhum elemento satisfaz a condição -> retorna -1
# ---------------------------------------------------------------------------

def test_r1_nenhum_valor_satisfaz_retorna_menos_um():
    # 2 aparece 1 vez (< 2), 3 aparece 1 vez (< 3)
    assert search([2, 3]) == -1


def test_r1_lista_unitaria_valor_1_retorna_1():
    # 1 aparece 1 vez, 1 >= 1 -> satisfaz
    assert search([1]) == 1


def test_r1_lista_unitaria_valor_maior_que_1_retorna_menos_um():
    # 2 aparece 1 vez, 1 < 2 -> não satisfaz
    assert search([2]) == -1


def test_r1_lista_unitaria_valor_grande_retorna_menos_um():
    assert search([100]) == -1


# ---------------------------------------------------------------------------
# R1 — Limite de frequência: frequência == valor (satisfaz, frq >= i)
# ---------------------------------------------------------------------------

def test_r1_frequencia_igual_ao_valor_satisfaz_2():
    # 2 aparece exatamente 2 vezes
    assert search([2, 2]) == 2


def test_r1_frequencia_igual_ao_valor_satisfaz_3():
    # 3 aparece exatamente 3 vezes
    assert search([3, 3, 3]) == 3


# ---------------------------------------------------------------------------
# R1 — Limite de frequência: frequência == valor - 1 (não satisfaz)
# ---------------------------------------------------------------------------

def test_r1_frequencia_um_abaixo_do_valor_nao_satisfaz():
    # 2 aparece 1 vez (valor - 1)
    assert search([2]) == -1


def test_r1_frequencia_um_abaixo_do_valor_3_nao_satisfaz():
    # 3 aparece 2 vezes (valor - 1)
    assert search([3, 3]) == -1


# ---------------------------------------------------------------------------
# R1 — Caminho: retorna o MAIOR inteiro que satisfaz (laço sobrescreve ans)
# ---------------------------------------------------------------------------

def test_r1_retorna_o_maior_quando_ha_varios_candidatos():
    # 1 (freq 1 >= 1), 2 (freq 2 >= 2) -> maior é 2
    assert search([1, 2, 2]) == 2


def test_r1_retorna_maior_entre_tres_candidatos():
    # 1 (freq 1), 2 (freq 2), 3 (freq 3) -> maior é 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_candidato_menor_nao_substitui_maior():
    # 3 satisfaz (freq 3); 1 também satisfaz mas é menor -> resultado 3
    assert search([3, 3, 3, 1]) == 3


def test_r1_maior_valor_nao_satisfeito_nao_aparece_mas_menor_sim():
    # 4 aparece 3 vezes (< 4), 2 aparece 2 vezes (>= 2) -> 2
    assert search([4, 4, 4, 2, 2]) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho: valor 1 é o único candidato
# ---------------------------------------------------------------------------

def test_r1_unico_candidato_valor_1():
    # 1 aparece 1 vez; 2 aparece 1 vez (não satisfaz)
    assert search([1, 2]) == 1


def test_r1_valor_1_com_multiplas_ocorrencias_ainda_retorna_maior_possivel():
    # 1 aparece 3 vezes (satisfaz), 2 aparece 1 vez (não satisfaz) -> 1
    assert search([1, 1, 1, 2]) == 1


# ---------------------------------------------------------------------------
# R1 — Laço: intervalo range(1, len(frq)) não inclui índice 0
# ---------------------------------------------------------------------------

def test_r1_zero_nao_e_candidato_mesmo_que_presente():
    # Entradas são positivas; a função itera a partir de 1.
    # Lista com apenas um valor 1 -> resultado 1, nunca 0.
    assert search([1]) == 1


# ---------------------------------------------------------------------------
# R1 — max(lst) determina tamanho de frq; valores grandes
# ---------------------------------------------------------------------------

def test_r1_valor_grande_com_frequencia_suficiente():
    lst = [10] * 10
    assert search(lst) == 10


def test_r1_valor_grande_com_frequencia_insuficiente():
    lst = [10] * 9
    assert search(lst) == -1


def test_r1_mistura_valor_grande_e_pequeno_satisfazendo():
    # 5 aparece 5 vezes (satisfaz); 1 aparece 1 vez (satisfaz) -> 5
    lst = [5, 5, 5, 5, 5, 1]
    assert search(lst) == 5


# ---------------------------------------------------------------------------
# R1 — Ordem da lista não altera o resultado
# ---------------------------------------------------------------------------

def test_r1_ordem_de_entrada_nao_altera_resultado():
    assert search([2, 1, 2, 3, 3, 3]) == search([3, 3, 3, 2, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Entradas repetidas em grande volume
# ---------------------------------------------------------------------------

def test_r1_lista_com_todos_iguais_a_um():
    assert search([1] * 50) == 1


def test_r1_lista_grande_sem_candidatos():
    # Cada valor 2..6 aparece menos vezes que seu valor
    lst = [2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 6]
    # 2: freq 1 (<2), 3: freq 2 (<3), 4: freq 3 (<4), 5: freq 4 (<5), 6: freq 5 (<6)
    assert search(lst) == -1


# ---------------------------------------------------------------------------
# Entradas inválidas / fora da especificação (comportamento atual)
# ---------------------------------------------------------------------------

def test_entrada_vazia_levanta_value_error():
    # max([]) lança ValueError: a especificação exige lista não vazia
    with pytest.raises(ValueError):
        search([])


def test_valor_zero_levanta_index_error_ou_ignora():
    # 0 é fora da especificação (inteiros positivos). O código faz frq[0] += 1,
    # que não quebra; 0 nunca é candidato, então resultado é -1.
    assert search([0]) == -1


def test_valor_zero_com_candidato_valido():
    # 0 é ignorado como candidato; 1 é candidato válido
    assert search([0, 1]) == 1


def test_valor_negativo_levanta_index_error():
    # frq[-1] acessa o último índice silenciosamente, mas max(lst) pode
    # ser negativo -> tamanho inválido. Para [-1]: max=-1, frq=[0]*0 = [],
    # frq[-1] lança IndexError.
    with pytest.raises(IndexError):
        search([-1])


def test_valor_negativo_com_positivo_valido():
    # max=1 -> frq tem tamanho 2; frq[-1] indexa frq[1]; -1 contribui para frq[1]
    # frq[1] = 2 (1 aparece uma vez + -1 indexa o mesmo slot) -> 1 satisfaz
    assert search([1, -1]) == 1
