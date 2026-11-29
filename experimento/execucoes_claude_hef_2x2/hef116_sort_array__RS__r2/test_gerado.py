import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenar por quantidade de bits 1 (ascendente); empate por valor decimal
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos():
    # Exemplo literal da docstring
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_docstring_negativos():
    # Exemplo literal da docstring (negativos: bin() usa sinal + magnitude)
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_r1_exemplo_docstring_com_zero():
    # Exemplo literal da docstring (inclui zero)
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_ordena_por_quantidade_de_bits_um():
    # 7 (111)=3 bits, 8 (1000)=1 bit, 3 (11)=2 bits, 1 (1)=1 bit
    # Esperado: contagem crescente -> [1, 8] (1 bit), [3] (2 bits), [7] (3 bits)
    assert sort_array([7, 3, 8, 1]) == [1, 8, 3, 7]


def test_r1_desempate_por_valor_decimal_mesma_contagem():
    # Todos com 2 bits em 1: 3, 5, 6 -> ordenados por valor decimal
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_desempate_nao_depende_da_ordem_de_entrada():
    assert sort_array([6, 3, 5]) == [3, 5, 6]
    assert sort_array([5, 6, 3]) == [3, 5, 6]


def test_r1_contagem_de_bits_prevalece_sobre_valor():
    # 4 (100) tem 1 bit e vem antes de 3 (11) com 2 bits, apesar de 4 > 3
    assert sort_array([3, 4]) == [4, 3]


def test_r1_potencias_de_dois_mesmo_numero_de_bits():
    # 1, 2, 4, 8, 16 têm todos 1 bit -> ordem decimal
    assert sort_array([16, 4, 1, 8, 2]) == [1, 2, 4, 8, 16]


def test_r1_todos_iguais_mantem_valores():
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_r1_valores_iguais_com_outros_bits():
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


# ---------------------------------------------------------------------------
# R1 (caminho de entrada) — Limites e casos especiais
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([42]) == [42]


def test_r1_um_unico_elemento_zero():
    assert sort_array([0]) == [0]


def test_r1_apenas_zero_e_um():
    # 0 tem 0 bits 1; 1 tem 1 bit 1
    assert sort_array([1, 0]) == [0, 1]


def test_r1_zero_sempre_primeiro_entre_nao_negativos():
    assert sort_array([0, 1, 2, 3]) == [0, 1, 2, 3]


def test_r1_nao_modifica_lista_original():
    entrada = [7, 3, 8, 1]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [3, 1, 2]
    resultado = sort_array(entrada)
    assert resultado is not entrada


def test_r1_retorna_lista():
    assert isinstance(sort_array([3, 1, 2]), list)


def test_r1_preserva_quantidade_de_elementos():
    entrada = [7, 3, 8, 1, 3, 1]
    assert len(sort_array(entrada)) == len(entrada)


def test_r1_preserva_multiconjunto_de_elementos():
    entrada = [7, 3, 8, 1, 3, 1]
    assert sorted(sort_array(entrada)) == sorted(entrada)


# ---------------------------------------------------------------------------
# R1 (valores negativos) — bin() de negativos usa magnitude com sinal
# ---------------------------------------------------------------------------

def test_r1_negativos_contagem_pela_magnitude():
    # bin(-1)[2:] == '1' ; bin(-2)[2:] == '10' ; bin(-3)[2:] == '11'
    # Contagem: -1->1, -2->1, -3->2 ; desempate: -2 < -1 ; depois -3
    assert sort_array([-3, -1, -2]) == [-2, -1, -3]


def test_r1_negativos_e_positivos_misturados():
    # 3 (11)=2 bits; -3 -> '11'=2 bits; 1 -> 1 bit; -1 -> 1 bit
    # Grupo 1 bit: -1, 1 ; grupo 2 bits: -3, 3 (ordem decimal: -3 < 3)
    assert sort_array([3, -3, 1, -1]) == [-1, 1, -3, 3]


def test_r1_negativos_zero_incluido():
    # bin(0)[2:] == '0' -> 0 bits 1
    assert sort_array([-1, 0]) == [0, -1]


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual (propagação de exceções)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    # bin(float) não é suportado
    with pytest.raises(TypeError):
        sort_array([1, 2.5, 3])


def test_r1_elemento_string_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1, None, 3])


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)
