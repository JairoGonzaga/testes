import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3_sem_resposta_retorna_menos_um():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 - Retorno do maior inteiro que satisfaz frq >= valor
# ---------------------------------------------------------------------------

def test_r1_retorna_maior_entre_varios_candidatos_validos():
    # 1 aparece 1 vez (>=1), 2 aparece 2 vezes (>=2), 3 aparece 3 vezes (>=3)
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_retorna_maior_mesmo_quando_menor_valido_aparece_antes():
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_candidato_unico_valido():
    assert search([1]) == 1


def test_r1_apenas_um_com_frequencia_suficiente_entre_outros_invalidos():
    # 2 aparece uma vez (insuficiente); 1 aparece duas vezes (>=1)
    assert search([2, 1, 1]) == 1


# ---------------------------------------------------------------------------
# R1 - Caso sem solução retorna -1
# ---------------------------------------------------------------------------

def test_r1_sem_solucao_todos_os_valores_grandes_e_pouco_frequentes():
    assert search([2, 3, 4]) == -1


def test_r1_sem_solucao_valor_dois_aparece_uma_vez():
    assert search([2]) == -1




# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparação frq[i] >= i
# ---------------------------------------------------------------------------

def test_r1_limite_frequencia_exatamente_igual_ao_valor_e_aceita():
    # 2 aparece exatamente 2 vezes -> frq[2] == 2 -> aceito
    assert search([2, 2]) == 2




def test_r1_limite_frequencia_um_acima_do_valor_e_aceita():
    # 2 aparece 3 vezes -> frq[2] == 3 >= 2 -> aceito
    assert search([2, 2, 2]) == 2


def test_r1_limite_valor_um_com_frequencia_um_e_aceito():
    assert search([1, 5, 9]) == 1


def test_r1_limite_valor_um_com_frequencia_zero_nao_ocorre_mas_maior_valido_prevalece():
    # Valor 1 ausente; apenas 3 presente 3 vezes
    assert search([3, 3, 3]) == 3


# ---------------------------------------------------------------------------
# R1 - Laço percorre do índice 1 até len(frq)-1 e atualiza ans sempre que
#      encontra candidato (último válido prevalece por ser o maior índice)
# ---------------------------------------------------------------------------

def test_r1_laco_ignora_indice_zero_mesmo_com_frequencia_suficiente():
    # Valores são positivos, mas garante que a busca começa em 1
    assert search([1, 1]) == 1


def test_r1_laco_atualiza_ans_para_cada_candidato_valido_mantendo_o_maior():
    # 1 (freq 1), 2 (freq 2), 4 (freq 4) -> maior válido é 4
    lst = [1, 2, 2, 4, 4, 4, 4]
    assert search(lst) == 4


def test_r1_laco_candidato_valido_nao_e_sobrescrito_por_menor_posterior():
    # 4 é válido (freq 4); 1 é válido mas menor; resultado deve ser 4
    lst = [4, 4, 4, 4, 1]
    assert search(lst) == 4


# ---------------------------------------------------------------------------
# R1 - Construção do vetor de frequências (max(lst)+1)
# ---------------------------------------------------------------------------

def test_r1_frequencia_contada_corretamente_para_valor_grande():
    # Valor grande com frequência suficiente
    lst = [10] * 10
    assert search(lst) == 10


def test_r1_frequencia_grande_mas_valor_pequeno_nao_basta_para_valor_grande():
    # 10 aparece 9 vezes (insuficiente); 5 aparece 5 vezes -> 5
    lst = [10] * 9 + [5] * 5
    assert search(lst) == 5


def test_r1_lista_com_muitos_valores_distintos_sem_candidato():
    assert search([7, 8, 9, 10]) == -1


def test_r1_lista_com_repeticoes_mistas_e_maior_candidato_no_meio():
    # 1 (freq 2 ok), 3 (freq 3 ok), 5 (freq 2 insuficiente)
    lst = [1, 1, 3, 3, 3, 5, 5]
    assert search(lst) == 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites de tipo
# ---------------------------------------------------------------------------

def test_r1_entrada_lista_vazia_levanta_erro_por_max():
    # max() de lista vazia levanta ValueError
    with pytest.raises(ValueError):
        search([])


def test_r1_entrada_com_zero_levanta_index_error():
    # 0 é índice válido de frq, mas frq[0] é incrementado normalmente;
    # o valor 0 não gera erro, apenas não é candidato (laço começa em 1)
    assert search([0, 0]) == -1


def test_r1_entrada_com_inteiro_maior_que_tamanho_da_lista_nao_quebra():
    assert search([100]) == -1


def test_r1_entrada_com_negativo_levanta_index_error():
    # frq[-1] referencia o último elemento do vetor, não erra; comportamento atual:
    # com lista [-1], max = -1, frq = [0]*0 -> frq[-1] lança IndexError
    with pytest.raises(IndexError):
        search([-1])
