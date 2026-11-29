import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação por quantidade de bits 1 (ascendente) e, em empate, por valor decimal
# ---------------------------------------------------------------------------







def test_r1_ordena_por_quantidade_de_uns():
    # 7 (111)=3 uns, 8 (1000)=1 um, 3 (11)=2 uns, 1 (1)=1 um
    # Ordem esperada: 1 e 8 (1 um), depois 3 (2 uns), depois 7 (3 uns)
    assert sort_array([7, 8, 3, 1]) == [1, 8, 3, 7]


def test_r1_desempate_por_valor_decimal_crescente():
    # Todos com 1 bit 1: 1, 2, 4, 8 -> ordenados pelo valor decimal
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_r1_desempate_por_valor_decimal_mesmo_numero_de_uns():
    # Todos com 2 bits 1: 3 (11), 5 (101), 6 (110), 9 (1001)
    assert sort_array([9, 6, 3, 5]) == [3, 5, 6, 9]


def test_r1_quantidade_de_uns_tem_prioridade_sobre_valor():
    # 15 (1111) tem 4 uns e é maior, mas 16 (10000) tem 1 um e deve vir antes
    assert sort_array([15, 16]) == [16, 15]


# ---------------------------------------------------------------------------
# Valores-limite: zero, um, potências de dois e fronteiras de bits
# ---------------------------------------------------------------------------

def test_r1_limite_zero_tem_zero_uns_e_vem_primeiro():
    # bin(0)[2:] == '0' -> 0 uns
    assert sort_array([1, 0]) == [0, 1]


def test_r1_limite_zero_isolado():
    assert sort_array([0]) == [0]


def test_r1_limite_um_isolado():
    assert sort_array([1]) == [1]


def test_r1_limite_potencias_de_dois_mesmo_numero_de_uns():
    # 1, 2, 4, 8, 16, 32 possuem todos 1 bit 1
    assert sort_array([32, 16, 8, 4, 2, 1]) == [1, 2, 4, 8, 16, 32]


def test_r1_limite_fronteira_de_bits_2_pow_n_menos_1():
    # 2^n - 1 tem n uns; deve ser posicionado após números com menos uns
    # 1 (1 um), 3 (2 uns), 7 (3 uns), 15 (4 uns), 2 (1 um), 4 (1 um)
    assert sort_array([15, 7, 3, 1, 2, 4]) == [1, 2, 4, 3, 7, 15]


def test_r1_limite_numero_com_um_bit_a_mais():
    # 4 (100) tem 1 um; 5 (101) tem 2 uns; 3 (11) tem 2 uns; 6 (110) tem 2 uns
    assert sort_array([5, 4, 3, 6]) == [4, 3, 5, 6]


# ---------------------------------------------------------------------------
# Valores negativos (comportamento atual via bin() e contagem de '1')
# ---------------------------------------------------------------------------



def test_r1_negativos_misturados_com_positivos():
    # bin(-3)[2:] == '3'? Não: bin(-3) == '-0b11', [2:] == 'b11' -> conta '1' = 2
    # Verificação empírica da implementação atual:
    # -1 -> bin '-0b1' -> [2:] '1' -> 1 um
    # 1  -> 1 um
    # -2 -> '-0b10' -> [2:] '10' -> 1 um
    # 2  -> 1 um
    # Todos com 1 um; desempate por valor decimal crescente
    assert sort_array([2, -2, 1, -1]) == [-2, -1, 1, 2]




# ---------------------------------------------------------------------------
# Lista vazia, duplicatas e estabilidade
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_elementos_duplicados_sao_mantidos():
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_todos_iguais_permanece_igual():
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    # sorted() não modifica a lista original
    entrada = [7, 8, 3, 1]
    saida = sort_array(entrada)
    assert saida == [1, 8, 3, 7]
    assert entrada == [7, 8, 3, 1]


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(sort_array([3, 1, 2]), list)


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos não suportados
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(42)


def test_r1_elementos_nao_inteiros_levantam_type_error():
    # bin() não aceita float
    with pytest.raises(TypeError):
        sort_array([1.5, 2])


def test_r1_elementos_string_levantam_type_error():
    with pytest.raises(TypeError):
        sort_array(["1", "2"])


def test_r1_tupla_de_entrada_retorna_lista():
    # sorted() aceita qualquer iterável e devolve lista
    assert sort_array((3, 1, 2)) == [1, 2, 3]
