import pytest
from alvo import search


# R1 - Exemplos da docstring

def test_r1_exemplo_1_retorna_2():
    # frequência de 2 é 2 (>= 2), maior candidato válido
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_2_retorna_3():
    # 4 aparece 3 vezes (<4), 3 aparece 3 vezes (>=3), maior válido é 3
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_3_retorna_menos_um():
    # nenhum inteiro satisfaz frequência >= valor
    assert search([5, 5, 4, 4, 4]) == -1


# R1 - Frequência deve ser maior ou igual ao valor (fronteira)

def test_r1_frequencia_igual_ao_valor_e_aceita():
    # 3 aparece exatamente 3 vezes
    assert search([3, 3, 3]) == 3


def test_r1_frequencia_uma_unidade_abaixo_do_valor_nao_e_aceita():
    # 3 aparece 2 vezes (< 3), logo não é válido
    assert search([3, 3]) == -1


def test_r1_frequencia_uma_unidade_acima_do_valor_e_aceita():
    # 2 aparece 3 vezes (>= 2), válido
    assert search([2, 2, 2]) == 2


# R1 - Retorna o maior inteiro válido entre vários candidatos

def test_r1_retorna_o_maior_entre_varios_candidatos_validos():
    # 1 (freq 1) e 2 (freq 2) são válidos; deve retornar 2
    assert search([1, 2, 2]) == 2


def test_r1_retorna_maior_mesmo_que_menor_apareça_primeiro():
    assert search([2, 2, 1]) == 2


# R1 - Inteiros devem ser maiores que zero (valor 1 é o menor válido)

def test_r1_valor_um_com_frequencia_um_e_valido():
    # 1 aparece 1 vez (>= 1), válido
    assert search([1]) == 1


def test_r1_lista_de_um_unico_elemento_sem_frequencia_suficiente():
    # 7 aparece 1 vez (< 7), inválido
    assert search([7]) == -1


# R1 - Lista com todos os elementos distintos

def test_r1_todos_distintos_com_valor_um_presente():
    # Todos aparecem 1 vez; apenas 1 satisfaz freq >= valor
    assert search([5, 4, 3, 2, 1]) == 1


def test_r1_todos_distintos_sem_valor_um_retorna_menos_um():
    assert search([5, 4, 3, 2]) == -1


# R1 - Frequência de um inteiro é o número de ocorrências na lista

def test_r1_frequencia_conta_todas_as_ocorrencias():
    # 4 aparece 4 vezes, válido
    assert search([4, 4, 4, 4]) == 4


def test_r1_frequencia_insuficiente_mesmo_com_muitos_elementos():
    # 4 aparece 3 vezes, não é válido; 1 aparece 1 vez, válido
    assert search([4, 4, 4, 1, 2]) == 1


# R1 - Lista com valores repetidos em grande quantidade

def test_r1_valor_grande_com_frequencia_grande_nao_e_valido_se_insuficiente():
    # 10 aparece 9 vezes (< 10), inválido
    assert search([10] * 9) == -1


def test_r1_valor_grande_com_frequencia_suficiente():
    assert search([10] * 10) == 10


# R1 - Lista não vazia (entrada válida mínima)

def test_r1_lista_nao_vazia_com_um_elemento_retorna_menos_um_quando_invalido():
    assert search([2]) == -1
