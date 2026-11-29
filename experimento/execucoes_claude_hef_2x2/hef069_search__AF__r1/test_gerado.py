import pytest
from alvo import search


# R1 — Retornar o maior inteiro > 0 cuja frequência na lista seja >= ao próprio valor.
# Se nenhum existir, retornar -1.


def test_r1_exemplo_1_docstring():
    # Frequências: 4->1, 1->2, 2->2, 3->1. Candidatos válidos: 1 (freq 2>=1), 2 (freq 2>=2).
    # Maior candidato: 2.
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_2_docstring():
    # Frequências: 1->1, 2->2, 3->3, 4->3. Candidatos válidos: 1, 2, 3 (freq 3>=3), 4 (freq 3<4 não).
    # Maior candidato: 3.
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_3_docstring_sem_candidato_retorna_menos_um():
    # 5 aparece 2 vezes (<5), 4 aparece 3 vezes (<4). Nenhum válido -> -1.
    assert search([5, 5, 4, 4, 4]) == -1


def test_r1_retorna_maior_entre_multiplos_candidatos():
    # 1 (freq 1), 2 (freq 2), 3 (freq 3): todos válidos; o maior é 3.
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_inteiro_com_frequencia_exatamente_igual_ao_valor_e_aceito():
    # Fronteira: freq == valor deve ser aceito (>=).
    assert search([2, 2]) == 2


def test_r1_frequencia_um_menos_que_valor_nao_e_aceita():
    # Fronteira: freq == valor - 1 não é suficiente.
    assert search([3, 3]) == -1


def test_r1_valor_um_com_frequencia_um_e_aceito():
    # Fronteira inferior: o menor valor positivo (1) com freq 1 satisfaz a regra.
    assert search([1]) == 1


def test_r1_unico_elemento_maior_que_um_retorna_menos_um():
    # Um único elemento k>1 tem freq 1 < k -> -1.
    assert search([7]) == -1


def test_r1_todos_iguais_a_um_retorna_um():
    assert search([1, 1, 1, 1]) == 1


def test_r1_maior_valor_valido_prevalece_sobre_menores():
    # 1 válido (freq 1), 2 válido (freq 2), 4 inválido (freq 1 < 4).
    # Resultado deve ser 2, não 4.
    assert search([1, 2, 2, 4]) == 2


def test_r1_candidato_maior_com_frequencia_suficiente():
    # 5 aparece 5 vezes -> válido e é o maior.
    assert search([5, 5, 5, 5, 5, 1]) == 5


def test_r1_nenhum_candidato_com_lista_de_valores_distintos_grandes():
    assert search([10, 20, 30]) == -1
