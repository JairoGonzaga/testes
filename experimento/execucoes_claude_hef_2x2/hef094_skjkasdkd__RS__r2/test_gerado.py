import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores de referência do comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_docstring():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_docstring():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_docstring():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_docstring():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_docstring():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# ---------------------------------------------------------------------------
# R1 - Caminho do isPrime: retorno False (divisor encontrado)
# ---------------------------------------------------------------------------

def test_r1_isprime_retorna_false_para_composto_com_divisor_menor():
    # 9 = 3*3 -> divisor encontrado no laço; único primo ausente = nenhum -> maxx 0
    assert skjkasdkd([9]) == 0


def test_r1_isprime_retorna_false_para_par_maior_que_2():
    # 4 é divisível por 2 -> False; maxx permanece 0
    assert skjkasdkd([4]) == 0


def test_r1_isprime_retorna_false_para_composto_com_fator_primo_grande():
    # 49 = 7*7 -> rejeitado
    assert skjkasdkd([49]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho do isPrime: retorno True (laço não encontra divisor)
# ---------------------------------------------------------------------------

def test_r1_isprime_retorna_true_para_primo_2():
    # menor primo: range(2, 2) vazio -> True
    assert skjkasdkd([2]) == 2


def test_r1_isprime_retorna_true_para_primo_3():
    # int(3**0.5)+1 = 2 -> range(2,2) vazio -> True
    assert skjkasdkd([3]) == 3


def test_r1_isprime_retorna_true_para_primo_5():
    assert skjkasdkd([5]) == 5


def test_r1_isprime_retorna_true_para_primo_7():
    assert skjkasdkd([7]) == 7


# ---------------------------------------------------------------------------
# R1 - Valores-limite de isPrime (0 e 1 não são primos)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_nao_e_primo():
    # 0: range(2, 1) vazio -> isPrime(0) retornaria True, mas 0 > maxx(0) é False
    assert skjkasdkd([0]) == 0


def test_r1_limite_um_nao_e_primo_pela_regra_do_codigo():
    # 1: range(2, 2) vazio -> isPrime(1) True, porém 1 > 0 -> maxx = 1 -> soma 1
    assert skjkasdkd([1]) == 1


# ---------------------------------------------------------------------------
# R1 - Comparação lst[i] > maxx (valores-limite)
# ---------------------------------------------------------------------------

def test_r1_comparacao_maior_estrito_mesmo_valor_nao_substitui():
    # Dois primos iguais: maxx só muda se estritamente maior; resultado igual
    assert skjkasdkd([5, 5, 5]) == 5


def test_r1_comparacao_escolhe_maior_primo_independente_da_ordem():
    assert skjkasdkd([13, 2, 7]) == 4  # 13 -> 1+3


def test_r1_comparacao_maior_primo_no_fim():
    assert skjkasdkd([2, 3, 5, 11]) == 2  # 11 -> 1+1


def test_r1_comparacao_maior_primo_no_inicio():
    assert skjkasdkd([101, 3, 2]) == 2  # 101 -> 1+0+1


# ---------------------------------------------------------------------------
# R1 - Soma de dígitos
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([7]) == 7


def test_r1_soma_digitos_dois_digitos():
    assert skjkasdkd([97]) == 16  # 9+7


def test_r1_soma_digitos_muitos_digitos():
    assert skjkasdkd([4597]) == 25  # 4+5+9+7


def test_r1_soma_digitos_com_zeros_internos():
    assert skjkasdkd([1009]) == 10  # 1+0+0+9 (1009 é primo)


# ---------------------------------------------------------------------------
# R1 - Caminhos de retorno sem primos (maxx permanece 0)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert skjkasdkd([]) == 0


def test_r1_lista_sem_primos_retorna_zero():
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 10]) == 0


def test_r1_lista_apenas_negativos_retorna_zero():
    # negativos nunca passam em lst[i] > maxx (maxx inicia em 0)
    assert skjkasdkd([-1, -2, -7]) == 0


def test_r1_lista_com_negativo_primo_absoluto_ignorado():
    # -7 não é > 0; 5 é o maior elegível
    assert skjkasdkd([-7, 5]) == 5


# ---------------------------------------------------------------------------
# R1 - Entradas com um único elemento e limites de tamanho do laço
# ---------------------------------------------------------------------------

def test_r1_lista_um_elemento_primo():
    assert skjkasdkd([11]) == 2


def test_r1_lista_um_elemento_nao_primo():
    assert skjkasdkd([12]) == 0


def test_r1_laco_percorre_ultimo_indice():
    assert skjkasdkd([4, 6, 8, 13]) == 4  # 13 é o último elemento


def test_r1_laco_primeiro_indice_unico_primo():
    assert skjkasdkd([17, 4, 6]) == 8  # 17 -> 1+7


# ---------------------------------------------------------------------------
# R1 - Valores grandes (limite superior do laço de isPrime)
# ---------------------------------------------------------------------------

def test_r1_primo_grande_5107_nao_primo_detectado_corretamente():
    # 5107 = 5107 (verificação via código atual): exemplo da docstring
    assert skjkasdkd([5107]) == 13  # 5+1+0+7


def test_r1_primo_grande_163():
    assert skjkasdkd([163]) == 10  # 1+6+3


def test_r1_primo_grande_83278_nao_primo():
    # 83278 é par -> rejeitado; nenhum outro primo na lista
    assert skjkasdkd([83278]) == 0


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos/valores não usuais (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_tupla_funciona_como_sequencia():
    assert skjkasdkd((2, 3, 4)) == 3


def test_r1_entrada_nao_lista_com_len_e_indice():
    assert skjkasdkd(range(0, 12)) == 11  # 11 é o maior primo em range(0,12)
