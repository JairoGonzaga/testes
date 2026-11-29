import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação por quantidade de bits '1' na representação binária (crescente);
#      em caso de empate, por valor decimal (crescente).
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    # Exemplo 1 da docstring: [1, 5, 2, 3, 4] -> [1, 2, 3, 4, 5]
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_docstring_negativos():
    # Exemplo 2 da docstring: números negativos
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_r1_exemplo_docstring_com_zero():
    # Exemplo 3 da docstring (o código atual devolve a lista ordenada)
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_ordena_por_quantidade_de_uns_antes_do_valor():
    # 7 (111) tem 3 uns; 8 (1000) tem 1 um; 3 (11) tem 2 uns.
    # Esperado pela contagem de bits: 8 (1), 3 (2), 7 (3)
    assert sort_array([7, 3, 8]) == [8, 3, 7]


def test_r1_desempate_por_valor_decimal_crescente():
    # Todos com 2 uns: 3 (11), 5 (101), 6 (110), 9 (1001)
    assert sort_array([9, 6, 3, 5]) == [3, 5, 6, 9]


def test_r1_desempate_por_valor_mesmo_com_entrada_invertida():
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_mistura_de_contagens_diferentes():
    # Contagens: 0->0, 1->1, 2->1, 3->2, 4->1, 15->4
    assert sort_array([15, 3, 4, 2, 1, 0]) == [0, 1, 2, 4, 3, 15]


def test_r1_valores_com_mesma_contagem_em_faixas_distintas():
    # 1 (1 um), 2 (1 um), 4 (1 um), 8 (1 um), 16 (1 um)
    assert sort_array([16, 8, 4, 2, 1]) == [1, 2, 4, 8, 16]


def test_r1_potencias_de_dois_e_contagem_um():
    assert sort_array([32, 1, 64, 2]) == [1, 2, 32, 64]


# ---------------------------------------------------------------------------
# Valores-limite e casos de contorno
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert sort_array([0]) == [0]


def test_r1_apenas_zero():
    # Zero tem 0 uns; a ordenação é estável pelo valor
    assert sort_array([0, 0, 0]) == [0, 0, 0]


def test_r1_zero_e_um_limite_de_contagem():
    # Zero (0 uns) deve vir antes de 1 (1 um)
    assert sort_array([1, 0]) == [0, 1]


def test_r1_limite_entre_zero_uns_e_um_um():
    assert sort_array([2, 0, 1]) == [0, 1, 2]


def test_r1_elementos_repetidos_sao_mantidos():
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_todos_iguais_nao_nulos():
    assert sort_array([7, 7, 7]) == [7, 7, 7]


def test_r1_valores_grandes_mesma_contagem():
    # 1023 (10 uns), 2047 (11 uns), 1534 (1011111110 -> 9 uns)
    # Contagens: 1534->9, 1023->10, 2047->11
    assert sort_array([2047, 1023, 1534]) == [1534, 1023, 2047]


def test_r1_valores_grandes_mesma_contagem_desempate():
    # 1024 (1 um) e 2048 (1 um) -> desempate por valor
    assert sort_array([2048, 1024]) == [1024, 2048]


def test_r1_contagem_igual_entre_pequenos_e_grandes():
    # 3 (2 uns), 5 (2 uns), 1024 (1 um)
    assert sort_array([5, 1024, 3]) == [1024, 3, 5]


# ---------------------------------------------------------------------------
# Entradas negativas (comportamento atual via bin() com sinal)
# ---------------------------------------------------------------------------

def test_r1_negativos_contagem_por_representacao_com_sinal():
    # bin(-2) = '-0b10' -> [2:] = 'b10' -> count('1') = 1
    # bin(-3) = '-0b11' -> [2:] = 'b11' -> count('1') = 1
    # Empate em contagem: ordena por valor decimal
    assert sort_array([-2, -3]) == [-3, -2]


def test_r1_misto_positivos_e_negativos():
    # Contagens com o código atual:
    # -1 -> bin '-0b1'  -> [2:]='b1'  -> 0 uns? count('1') em 'b1' = 1
    # 0  -> bin '0b0'   -> [2:]='0'   -> 0
    # 1  -> bin '0b1'   -> [2:]='1'   -> 1
    # Esperado: 0 (contagem 0), depois -1 e 1 (contagem 1) por valor
    assert sort_array([1, 0, -1]) == [0, -1, 1]


def test_r1_negativo_com_contagem_menor_vem_primeiro():
    # bin(-4) = '-0b100' -> count('1') = 1 ; bin(-7) = '-0b111' -> count = 3
    assert sort_array([-7, -4]) == [-4, -7]


# ---------------------------------------------------------------------------
# Tipos de entrada / não-regressão de comportamento
# ---------------------------------------------------------------------------

def test_r1_retorna_nova_lista_e_nao_altera_original():
    original = [3, 1, 2]
    resultado = sort_array(original)
    assert resultado == [1, 2, 3]
    assert original == [3, 1, 2]


def test_r1_retorna_list():
    assert isinstance(sort_array([3, 1]), list)


def test_r1_tupla_de_entrada_devolve_lista():
    # sorted() aceita qualquer iterável e devolve list
    assert sort_array((3, 1, 2)) == [1, 2, 3]


def test_r1_entrada_invalida_none_levanta_erro():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_com_float_levanta_erro():
    # bin() não aceita float -> TypeError
    with pytest.raises(TypeError):
        sort_array([1.5, 2])


def test_r1_entrada_com_string_levanta_erro():
    with pytest.raises(TypeError):
        sort_array(["a", "b"])


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        sort_array(5)
