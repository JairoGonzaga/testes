import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Ordenação por quantidade de bits 1 na representação binária (ascendente);
#      em caso de empate, por valor decimal (ascendente).
# ---------------------------------------------------------------------------







def test_r1_ordena_por_quantidade_de_uns():
    # 7 (111)=3 uns, 8 (1000)=1 um, 3 (11)=2 uns, 1 (1)=1 um
    # Esperado: uns crescentes -> 1 e 8 (1 um), 3 (2 uns), 7 (3 uns)
    assert sort_array([7, 8, 3, 1]) == [1, 8, 3, 7]


def test_r1_desempate_por_valor_decimal():
    # 1, 2, 4, 8 têm todos um único bit 1 -> ordem decimal
    assert sort_array([8, 4, 2, 1]) == [1, 2, 4, 8]


def test_r1_desempate_por_valor_decimal_mesmo_numero_de_uns():
    # 3 (11) e 5 (101) e 6 (110) têm 2 uns -> ordem decimal: 3, 5, 6
    assert sort_array([6, 5, 3]) == [3, 5, 6]


def test_r1_mistura_de_quantidades_e_empates():
    entrada = [15, 7, 3, 1, 0, 2, 4, 8, 5, 6]
    # uns: 0->0, 1->1, 2->1, 4->1, 8->1, 3->2, 5->2, 6->2, 7->3, 15->4
    esperado = [0, 1, 2, 4, 8, 3, 5, 6, 7, 15]
    assert sort_array(entrada) == esperado


def test_r1_negativos_usam_bin_com_sinal_ignorado_no_prefixo():
    # bin(-2) == '-0b10' -> bin(x)[2:] == 'b10' -> count('1') == 1
    # bin(-3) == '-0b11' -> bin(x)[2:] == 'b11' -> count('1') == 2
    # bin(-4) == '-0b100' -> bin(x)[2:] == 'b100' -> count('1') == 1
    # bin(-5) == '-0b101' -> bin(x)[2:] == 'b101' -> count('1') == 2
    # bin(-6) == '-0b110' -> bin(x)[2:] == 'b110' -> count('1') == 2
    # Contagens: -2:1, -4:1, -3:2, -5:2, -6:2 ; desempate decimal crescente
    # -> [-4, -2] (1 um, ordem decimal), depois [-6, -5, -3] (2 uns)
    entrada = [-2, -3, -4, -5, -6]
    esperado = [-4, -2, -6, -5, -3]
    assert sort_array(entrada) == esperado


def test_r1_negativos_nao_seguem_ordem_do_exemplo_da_docstring_de_forma_semantica():
    # Fixa o comportamento real do código para negativos (ordem por contagem
    # calculada sobre bin(x)[2:], que inclui o 'b' e ignora o sinal).
    assert sort_array([-1]) == [-1]
    assert sort_array([-1, -2]) == [-2, -1]


# ---------------------------------------------------------------------------
# Valores-limite e casos de borda (R1)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    assert sort_array([42]) == [42]


def test_r1_zero_isolado():
    assert sort_array([0]) == [0]


def test_r1_zero_tem_menos_uns_que_qualquer_positivo():
    # bin(0)[2:] == '0' -> 0 uns
    assert sort_array([1, 0]) == [0, 1]


def test_r1_elementos_repetidos_sao_preservados():
    assert sort_array([3, 1, 3, 1, 2, 2]) == [1, 1, 2, 2, 3, 3]


def test_r1_todos_iguais():
    assert sort_array([5, 5, 5]) == [5, 5, 5]


def test_r1_potencias_de_dois_mesma_contagem():
    entrada = [16, 2, 128, 1, 64, 4, 32, 8]
    assert sort_array(entrada) == [1, 2, 4, 8, 16, 32, 64, 128]


def test_r1_limite_contagem_um_versus_dois_uns():
    # 4 (100) tem 1 um; 6 (110) tem 2 uns; 3 (11) tem 2 uns
    assert sort_array([6, 4, 3]) == [4, 3, 6]


def test_r1_limite_decimal_adjacente_com_mesma_contagem():
    # 2 (10) e 3 (11): contagens 1 e 2 -> 2 vem antes
    # 4 (100) e 5 (101): contagens 1 e 2 -> 4 vem antes
    assert sort_array([5, 4, 3, 2]) == [2, 4, 3, 5]


def test_r1_nao_modifica_lista_original():
    original = [7, 1, 3]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_retorna_nova_lista():
    entrada = [3, 1, 2]
    resultado = sort_array(entrada)
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_tamanho_preservado():
    entrada = list(range(50))
    assert len(sort_array(entrada)) == 50


def test_r1_grandes_valores_inteiros():
    assert sort_array([2**40, 2**20 - 1, 1]) == [1, 2**40, 2**20 - 1]


def test_r1_mistura_positivos_negativos_e_zero():
    entrada = [0, -1, 1, -2, 2]
    # bin(-1)[2:]='b1' ->1 ; bin(1)='1' ->1 ; bin(-2)[2:]='b10'->1 ; bin(2)='10'->1 ; 0->0
    # contagem 1 para todos os não-zero; desempate decimal: -2, -1, 1, 2
    assert sort_array(entrada) == [0, -2, -1, 1, 2]


# ---------------------------------------------------------------------------
# Entradas inválidas (o código não as trata explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1, "2", 3])


def test_r1_elemento_float_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array([1.0, 2])
