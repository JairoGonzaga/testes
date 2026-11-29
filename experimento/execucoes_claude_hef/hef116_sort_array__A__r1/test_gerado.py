import pytest
from alvo import sort_array


# R1 — Ordenação por quantidade de bits 1 na representação binária (crescente);
#      em caso de empate, ordenar pelo valor decimal (crescente).

def test_r1_exemplo_da_docstring_ordenacao_basica():
    # Exemplo explícito da docstring
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_da_docstring_com_zero():
    # Exemplo explícito da docstring
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_ordena_por_quantidade_de_uns_antes_do_valor():
    # 7 (111) tem 3 uns, 8 (1000) tem 1 um, 3 (11) tem 2 uns.
    # Ordem esperada por nº de uns: 8 (1), 3 (2), 7 (3)
    assert sort_array([7, 3, 8]) == [8, 3, 7]


def test_r1_empate_de_uns_desempata_pelo_valor_decimal():
    # 1 (1 bit), 2 (1 bit), 4 (1 bit): todos com um bit 1 -> ordem decimal
    assert sort_array([4, 2, 1]) == [1, 2, 4]


def test_r1_empate_com_mesmo_numero_de_uns_em_grupos_misturados():
    # 3 (11) e 5 (101) têm 2 uns; 6 (110) tem 2 uns; 1 tem 1 um; 7 tem 3 uns
    # Esperado: [1] (1 um), [3, 5, 6] (2 uns, ordem decimal), [7] (3 uns)
    assert sort_array([7, 6, 5, 3, 1]) == [1, 3, 5, 6, 7]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: entrada vazia
    assert sort_array([]) == []


def test_r1_elemento_unico_permanece_igual():
    # Fronteira: um único elemento
    assert sort_array([42]) == [42]


def test_r1_zero_tem_zero_uns_e_vem_primeiro():
    # 0 tem nenhum bit 1, deve preceder qualquer valor positivo
    assert sort_array([1, 2, 0]) == [0, 1, 2]


def test_r1_so_zeros_permanece_igual():
    # Fronteira: apenas o valor 0 repetido
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_valores_repetidos_sao_preservados():
    # Duplicatas devem aparecer todas no resultado, ordenadas corretamente
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_potencias_de_dois_tem_um_unico_bit():
    # 1, 2, 4, 8, 16 têm exatamente um bit 1 -> ordem decimal
    assert sort_array([16, 2, 8, 1, 4]) == [1, 2, 4, 8, 16]


def test_r1_numeros_grandes_respeitam_contagem_de_uns():
    # 1023 (1111111111) tem 10 uns; 512 (1000000000) tem 1 um; 255 tem 8 uns
    assert sort_array([1023, 512, 255]) == [512, 255, 1023]


def test_r1_nao_modifica_semantica_de_contagem_com_mesmo_valor_decimal():
    # Mesmo valor repetido em posições diferentes: resultado é a mesma sequência
    assert sort_array([5, 5, 5]) == [5, 5, 5]


# Observação: a docstring também traz um exemplo com inteiros negativos
# (sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]), porém a regra
# especifica explicitamente "non-negative integers". Como a especificação
# não define o comportamento para negativos, não há teste para esse caso.
