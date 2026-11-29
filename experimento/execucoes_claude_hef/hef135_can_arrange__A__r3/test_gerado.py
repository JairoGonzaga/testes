import pytest
from alvo import can_arrange


# R1 — Retorna o maior índice de um elemento que não é maior que o elemento
# imediatamente anterior. Se não existir tal elemento, retorna -1.
# O array não contém valores duplicados.


def test_r1_exemplo_da_docstring_retorna_indice_3():
    # Exemplo fornecido: [1,2,4,3,5] -> o elemento 3 (índice 3) é menor que 4 (índice 2)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_da_docstring_sem_ocorrencia_retorna_menos_um():
    # Exemplo fornecido: array totalmente crescente não tem elemento menor que o anterior
    assert can_arrange([1, 2, 3]) == -1


def test_r1_retorna_maior_indice_quando_ha_varias_ocorrencias():
    # Duas quebras de ordem: índices 2 (2<4? não) — aqui 1>... ; a última é o índice 4
    # [1,3,2,5,4]: índice 2 (2<3) e índice 4 (4<5); o maior índice é 4
    assert can_arrange([1, 3, 2, 5, 4]) == 4


def test_r1_quebra_no_primeiro_elemento_consecutivo():
    # [5,1,2,3]: índice 1 (1<5) é a única quebra
    assert can_arrange([5, 1, 2, 3]) == 1


def test_r1_quebra_no_ultimo_indice():
    # [1,2,3,0]: única quebra no último índice
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_quebra_no_segundo_indice():
    # [2,1,3,4]: única quebra no índice 1
    assert can_arrange([2, 1, 3, 4]) == 1


def test_r1_array_decrescente_retorna_ultimo_indice():
    # Todo elemento é menor que o anterior: o maior índice é o último
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_r1_array_com_dois_elementos_em_ordem_crescente():
    assert can_arrange([1, 2]) == -1


def test_r1_array_com_dois_elementos_em_ordem_decrescente():
    # Quebra no índice 1
    assert can_arrange([2, 1]) == 1


def test_r1_array_com_um_elemento_retorna_menos_um():
    # Não há elemento imediatamente anterior, logo nenhuma quebra
    assert can_arrange([7]) == -1


def test_r1_array_vazio_retorna_menos_um():
    # Sem elementos não existe índice que satisfaça a condição
    assert can_arrange([]) == -1


def test_r1_valores_negativos_com_quebra():
    # [-3,-1,-2,0]: índice 2 (-2 < -1)
    assert can_arrange([-3, -1, -2, 0]) == 2


def test_r1_valores_negativos_sem_quebra():
    assert can_arrange([-5, -3, -1, 0]) == -1


def test_r1_quebra_com_valor_zero():
    # [0,1,-1]: índice 2 (-1 < 1)
    assert can_arrange([0, 1, -1]) == 2
