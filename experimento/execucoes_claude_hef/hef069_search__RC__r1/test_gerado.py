import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: laço de contagem e laço de busca
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_1_retorna_1():
    # frq = [0, 1]; frq[1] = 1 >= 1 -> ans = 1
    assert search([1]) == 1


def test_r1_lista_com_um_elemento_maior_que_1_retorna_menos_1():
    # frq[2] = 1 < 2 -> nenhum candidato
    assert search([2]) == -1


def test_r1_lista_com_um_elemento_grande_retorna_menos_1():
    assert search([100]) == -1


def test_r1_lista_so_com_um_repetido_que_satisfaz():
    # frq[1] = 2 >= 1 -> ans = 1
    assert search([1, 1]) == 1


def test_r1_lista_so_com_um_repetido_que_nao_satisfaz():
    # frq[2] = 2 >= 2 -> ans = 2 ; frq[1]=0 não satisfaz
    assert search([2, 2]) == 2


def test_r1_lista_so_com_um_repetido_insuficiente():
    # frq[3] = 2 < 3 -> -1
    assert search([3, 3]) == -1


def test_r1_quantidade_exatamente_igual_ao_valor_limite():
    # frq[3] = 3 >= 3 (limite inferior da comparação)
    assert search([3, 3, 3]) == 3


def test_r1_quantidade_uma_abaixo_do_valor_limite():
    # frq[3] = 2 < 3 (limite inferior da comparação)
    assert search([3, 3]) == -1


def test_r1_quantidade_uma_acima_do_valor_limite():
    # frq[3] = 4 >= 3
    assert search([3, 3, 3, 3]) == 3


def test_r1_retorna_maior_entre_candidatos_validos():
    # candidatos: 1 (freq 1), 2 (freq 2) -> maior é 2
    assert search([1, 2, 2]) == 2


def test_r1_retorna_maior_mesmo_com_candidato_menor_aparecendo_depois():
    # candidatos válidos: 1, 2 -> resultado 2
    assert search([2, 2, 1]) == 2


def test_r1_candidato_maior_invalido_nao_substitui_valido():
    # 3 aparece 2 vezes (< 3), então não é válido; 2 aparece 2 vezes (válido)
    assert search([2, 2, 3, 3]) == 2


def test_r1_multiplos_candidatos_retorna_o_maior_valido():
    # 1 (freq 1 ok), 2 (freq 2 ok), 3 (freq 3 ok), 4 (freq 2 não)
    assert search([1, 2, 2, 3, 3, 3, 4, 4]) == 3


def test_r1_nenhum_candidato_valido_em_lista_com_varios_valores():
    assert search([5, 5, 4, 4, 4]) == -1


def test_r1_valor_maior_que_frequencia_maxima_nao_entra():
    # frq[4] = 0 (não está na lista); laço itera até len(frq)-1
    assert search([1, 1, 1, 2, 2]) == 2


def test_r1_ultimo_indice_do_laco_e_considerado():
    # max(lst) = 5 -> frq de tamanho 6; índice 5 com freq 5 deve ser considerado
    assert search([5, 5, 5, 5, 5]) == 5


def test_r1_ultimo_indice_do_laco_abaixo_do_limite():
    # índice 5 com freq 4 < 5 -> -1
    assert search([5, 5, 5, 5]) == -1


def test_r1_primeiro_indice_do_laco_range_comeca_em_1():
    # zero não é avaliado pelo laço (range começa em 1), mesmo que frq[0] fosse elegível
    assert search([1]) == 1


def test_r1_valores_repetidos_em_ordem_crescente():
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_valores_repetidos_em_ordem_decrescente():
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_lista_com_todos_iguais_a_1():
    # frq[1] = n >= 1 -> 1
    assert search([1, 1, 1, 1, 1]) == 1


def test_r1_lista_grande_de_valores_unicos_grandes():
    # nenhum valor repetido o suficiente
    assert search(list(range(10, 20))) == -1


def test_r1_lista_com_valor_limite_zero_nao_e_positivo_mas_nao_tratado():
    # Entrada inválida pela regra (zero não é inteiro positivo).
    # O código atual: frq[0] += 1 é contado, mas o laço começa em 1 -> ignorado.
    assert search([0, 0, 1]) == 1


def test_r1_lista_so_zeros_retorna_menos_1():
    # Apenas frq[0] incrementado; laço começa em 1 -> -1
    assert search([0, 0, 0]) == -1


def test_r1_ordem_dos_elementos_nao_afeta_resultado():
    assert search([2, 1, 2]) == search([2, 2, 1]) == 2


def test_r1_lista_com_repeticoes_de_varios_valores_validos():
    # 1 (freq 1), 2 (freq 2), 3 (freq 3) -> 3
    assert search([3, 2, 1, 3, 2, 3]) == 3


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import search


def test_r1_frequencia_um_nao_satisfaz_valor_dois():
    # Original: frq[2] = 1 < 2 -> -1. Mutante (+= 2): frq[2] = 2 >= 2 -> 2.
    assert search([2]) == -1


def test_r1_frequencia_dois_nao_satisfaz_valor_tres():
    # Original: frq[3] = 2 < 3 -> -1. Mutante (+= 2): frq[3] = 4 >= 3 -> 3.
    assert search([3, 3]) == -1


def test_r1_frequencia_um_nao_satisfaz_valor_tres():
    # Original: frq[3] = 1 < 3 -> -1. Mutante: frq[3] = 2 < 3 -> -1 (sem distinção).
    # Mantido como complemento: valida que apenas frequência real conta.
    assert search([3, 1]) == 1


def test_r1_frequencia_dois_nao_satisfaz_valor_quatro_com_outro_valido():
    # Original: frq[4] = 2 < 4; frq[1] = 1 >= 1 -> 1. Mutante: frq[4] = 4 >= 4 -> 4.
    assert search([4, 4, 1]) == 1


def test_r1_frequencia_tres_nao_satisfaz_valor_cinco():
    # Original: frq[5] = 3 < 5 -> -1. Mutante: frq[5] = 6 >= 5 -> 5.
    assert search([5, 5, 5]) == -1


def test_r1_frequencia_quatro_nao_satisfaz_valor_cinco():
    # Original: frq[5] = 4 < 5 -> -1. Mutante: frq[5] = 8 >= 5 -> 5.
    assert search([5, 5, 5, 5]) == -1


def test_r1_candidato_com_frequencia_real_insuficiente_e_ignorado():
    # Original: frq[2] = 1 < 2 ignorado; frq[1] = 2 >= 1 -> 1.
    # Mutante: frq[2] = 2 >= 2 -> 2 (distingue).
    assert search([1, 1, 2]) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import search


def test_r1_frequencia_real_um_nao_basta_para_valor_dois():
    assert search([2]) == -1


def test_r1_frequencia_real_dois_nao_basta_para_valor_tres():
    assert search([3, 3]) == -1


def test_r1_frequencia_real_dois_nao_basta_para_valor_quatro_com_outro_valido():
    assert search([4, 4, 1]) == 1


def test_r1_frequencia_real_um_nao_basta_para_valor_dois_com_outro_valido():
    assert search([1, 1, 2]) == 1


def test_r1_frequencia_real_quatro_nao_basta_para_valor_cinco():
    assert search([5, 5, 5, 5]) == -1


def test_r1_frequencia_real_tres_nao_basta_para_valor_cinco():
    assert search([5, 5, 5]) == -1
