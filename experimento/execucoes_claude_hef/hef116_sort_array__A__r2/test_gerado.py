import pytest
from alvo import sort_array


# R1 — Ordenar por quantidade de bits '1' na representação binária (crescente);
#       em caso de empate, ordenar pelo valor decimal (crescente).

def test_r1_exemplo_da_docstring_positivos():
    # Exemplo explícito da docstring
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_da_docstring_com_zero():
    # Exemplo explícito da docstring
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_ordena_por_quantidade_de_uns():
    # 7 (111)=3 uns, 8 (1000)=1 um, 3 (11)=2 uns, 5 (101)=2 uns
    # Esperado: 8 (1 um), 3 e 5 (2 uns, desempate por valor), 7 (3 uns)
    assert sort_array([7, 3, 8, 5]) == [8, 3, 5, 7]


def test_r1_desempate_por_valor_decimal_com_mesma_quantidade_de_uns():
    # 1, 2, 4, 8 têm todos exatamente um bit '1'; devem sair por valor decimal
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_r1_desempate_por_valor_mesmo_que_entrada_desordenada():
    # 3 (11) e 5 (101) e 6 (110) têm dois uns
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_lista_vazia():
    # Fronteira: lista vazia
    assert sort_array([]) == []


def test_r1_elemento_unico():
    # Fronteira: um único elemento
    assert sort_array([42]) == [42]


def test_r1_zero_tem_zero_uns_e_vem_primeiro():
    # 0 não possui bits '1'; deve preceder qualquer número com ao menos um bit '1'
    assert sort_array([1, 2, 0]) == [0, 1, 2]


def test_r1_lista_ja_ordenada_permanece_igual():
    assert sort_array([0, 1, 2, 3, 4, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_lista_com_repetidos():
    # Repetidos têm mesma quantidade de uns e mesmo valor; ficam juntos
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_potencias_de_dois_e_numeros_grandes():
    # 1024 (1 bit), 15 (4 bits), 16 (1 bit), 31 (5 bits)
    # Esperado: 16 e 1024 (1 bit, por valor), 15 (4 bits), 31 (5 bits)
    assert sort_array([31, 15, 1024, 16]) == [16, 1024, 15, 31]


def test_r1_ordem_por_bits_nao_por_valor():
    # 3 (dois uns) deve vir depois de 4 (um um), embora 3 < 4
    assert sort_array([3, 4]) == [4, 3]


# Nota: a regra R1 trata apenas de inteiros não negativos. Os exemplos com
# negativos presentes na docstring não são confiáveis pela própria especificação
# (a docstring afirma "non-negative integers"), por isso não são testados aqui.
