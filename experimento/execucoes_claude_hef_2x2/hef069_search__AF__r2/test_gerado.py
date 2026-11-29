import pytest
from alvo import search


# R1 — Retorna o maior inteiro > 0 cuja frequência na lista é >= ao próprio valor.
# Se nenhum existir, retorna -1.

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_1_docstring():
    # 2 aparece 2 vezes (2 >= 2); 3 aparece 1 vez (1 < 3); 4 aparece 1 vez (1 < 4)
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_2_docstring():
    # 3 aparece 3 vezes (3 >= 3); 4 aparece 3 vezes (3 < 4)
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_3_docstring_sem_candidato_retorna_menos_um():
    # 4 aparece 3 vezes (3 < 4); 5 aparece 2 vezes (2 < 5)
    assert search([5, 5, 4, 4, 4]) == -1


# --- Fronteira de frequência: frequência igual ao valor (R1) ---

def test_r1_frequencia_igual_ao_valor_e_aceita():
    # 1 aparece 1 vez (1 >= 1)
    assert search([1]) == 1


def test_r1_frequencia_um_abaixo_do_valor_nao_e_aceita():
    # 2 aparece 1 vez (1 < 2)
    assert search([2]) == -1


def test_r1_frequencia_exatamente_igual_em_valor_maior():
    # 3 aparece exatamente 3 vezes (3 >= 3)
    assert search([3, 3, 3]) == 3


def test_r1_frequencia_maior_que_valor_e_aceita():
    # 2 aparece 5 vezes (5 >= 2)
    assert search([2, 2, 2, 2, 2]) == 2


# --- Escolha do maior valor entre candidatos (R1) ---

def test_r1_retorna_maior_entre_multiplos_candidatos():
    # 1 (freq 1 >= 1), 2 (freq 2 >= 2) são candidatos; o maior é 2
    assert search([1, 2, 2]) == 2


def test_r1_retorna_maior_mesmo_com_candidato_menor_mais_frequente():
    # 1 aparece 10 vezes (candidato), 3 aparece 3 vezes (candidato); maior é 3
    assert search([1] * 10 + [3, 3, 3]) == 3


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert search([2, 3, 3, 3, 2, 1]) == search([1, 2, 2, 3, 3, 3])


# --- Ausência de candidatos (R1) ---

def test_r1_todos_os_valores_com_frequencia_insuficiente_retorna_menos_um():
    # 2 aparece 1 vez, 3 aparece 1 vez, 4 aparece 1 vez
    assert search([2, 3, 4]) == -1


def test_r1_lista_com_apenas_valores_grandes_retorna_menos_um():
    # 10 aparece 2 vezes (2 < 10)
    assert search([10, 10]) == -1


# --- Valores-limite do domínio: inteiros positivos (R1) ---

def test_r1_valor_um_com_frequencia_um_e_candidato():
    assert search([1, 5, 6]) == 1


def test_r1_valor_um_sem_frequencia_suficiente_nao_e_candidato():
    # 1 aparece 1 vez, 5 aparece 1 vez, 6 aparece 1 vez -> nenhum candidato
    # (1 >= 1 seria verdadeiro para 1, então usamos uma lista onde 1 não é candidato
    # impossível: 1 com freq 1 é sempre candidato; este caso testa que 1 é escolhido)
    assert search([7, 1]) == 1


# --- Valores grandes e listas maiores (R1) ---

def test_r1_valor_grande_com_frequencia_suficiente():
    lst = [100] * 100
    assert search(lst) == 100


def test_r1_valor_grande_com_frequencia_insuficiente():
    lst = [100] * 99
    assert search(lst) == -1


def test_r1_lista_longa_com_um_unico_candidato():
    lst = list(range(2, 1000))  # cada valor aparece 1 vez
    lst += [7] * 7               # 7 aparece 7 vezes -> candidato
    assert search(lst) == 7
