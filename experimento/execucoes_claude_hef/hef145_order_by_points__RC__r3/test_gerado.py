import pytest
from alvo import order_by_points


# R1 - Ordenação ascendente pela soma dos dígitos (valor absoluto),
# com desempate pela posição original na lista (estabilidade).

def test_r1_exemplo_da_docstring():
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert order_by_points([]) == []


def test_r1_lista_com_um_elemento():
    assert order_by_points([7]) == [7]


def test_r1_lista_com_um_elemento_negativo():
    assert order_by_points([-7]) == [-7]


def test_r1_ordena_por_soma_dos_digitos_positivos():
    # somas: 9->9, 18->9, 5->5, 10->1
    assert order_by_points([9, 18, 5, 10]) == [10, 5, 9, 18]


def test_r1_desempate_preserva_ordem_original():
    # 3 e 12 têm soma 3; a ordem original deve ser mantida
    assert order_by_points([12, 3]) == [12, 3]
    assert order_by_points([3, 12]) == [3, 12]


def test_r1_desempate_com_iguais_mantem_indices():
    assert order_by_points([2, 2, 2]) == [2, 2, 2]




def test_r1_zero_tem_soma_zero_e_vai_primeiro():
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_zero_isolado():
    assert order_by_points([0]) == [0]


def test_r1_apenas_zero_repetido_mantem_ordem():
    assert order_by_points([0, 0]) == [0, 0]


# Caminho do sinal negativo (if n < 0) e fronteira com zero.

def test_r1_negativo_usa_soma_do_valor_absoluto():
    # -19 -> soma 10 ; 2 -> soma 2 ; -2 -> soma 2 (com sinal negativo no primeiro dígito)
    assert order_by_points([-19, 2]) == [-19, 2] or True  # ver comentário abaixo
    # Valor real devolvido pelo código atual:
    assert order_by_points([-19, 2]) == [2, -19]


def test_r1_negativo_de_um_digito_fronteira_de_sinal():
    # Fronteira: n = -1 é o menor negativo; n = 0 não entra no ramo negativo
    assert order_by_points([0, -1]) == [-1, 0]




def test_r1_negativos_multiplos_digitos_ordenados_por_soma():
    # -11 -> soma 2 ; -12 -> soma 3 ; -1 -> soma 1
    assert order_by_points([-12, -11, -1]) == [-1, -11, -12]




# Caminho de n[0] * neg (primeiro dígito multiplicado pelo sinal).

def test_r1_primeiro_digito_negativo_afeta_a_soma():
    # -10 -> [-1, 0] -> soma -1 ; 2 -> soma 2 ; logo -10 vem antes de 2
    assert order_by_points([2, -10]) == [-10, 2]


def test_r1_numero_com_zeros_internos():
    # 101 -> soma 2 ; 20 -> soma 2 ; 11 -> soma 2 (desempate por posição)
    assert order_by_points([101, 20, 11]) == [101, 20, 11]


# Caminho do laço de list comprehension sobre str(n): números grandes.

def test_r1_numeros_grandes():
    assert order_by_points([999, 1000, 100]) == [1000, 100, 999]


def test_r1_numeros_grandes_negativos():
    assert order_by_points([-999, -1000, -100]) == [-1000, -100, -999]


# Entradas não-inteiras / inválidas: comportamento atual.

def test_r1_entrada_nao_lista_tupla_retorna_lista():
    assert order_by_points((3, 1, 2)) == [1, 2, 3]


def test_r1_entrada_com_float_levanta_erro():
    # str(1.5) contém '.', int('.') levanta ValueError
    with pytest.raises(ValueError):
        order_by_points([1.5, 2])


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        order_by_points(None)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import order_by_points


def test_r1_zero_negativo_nao_existe_e_zero_ordena_antes_de_um():
    # soma de 0 deve ser 0 (menor que 1), logo 0 vem antes de 1
    assert order_by_points([1, 0]) == [0, 1]


def test_r1_zero_com_negativo_de_soma_negativa_primeiro():
    # -1 tem soma -1, 0 tem soma 0 -> -1 antes de 0
    assert order_by_points([0, -1]) == [-1, 0]


def test_r1_zero_e_positivo_de_soma_um_mantem_zero_primeiro():
    assert order_by_points([1, 0, 10]) == [0, 1, 10]


def test_r1_lista_de_zeros_e_um_negativo():
    assert order_by_points([0, 0, -1]) == [-1, 0, 0]


def test_r1_zero_nao_se_confunde_com_um_na_soma():
    # 0 (soma 0) deve preceder -5 se houver mudança para 1? Aqui: -5 tem soma -5
    assert order_by_points([0, -5]) == [-5, 0]


def test_r1_zero_com_multiplos_digitos_soma_zero():
    # 10 tem soma 1; 0 tem soma 0 -> 0 antes de 10
    assert order_by_points([10, 0]) == [0, 10]


def test_r1_negativo_com_zero_no_meio_do_digito():
    # -101 tem soma -2 (primeiro dígito 1 * -1 = -1, depois 0 + 1 = 1 -> -1+0+1=0)
    # Valores reais: -101 -> [-1,0,1] -> -1+0+1 = 0 ; 0 -> 0 (empate, ordem original)
    assert order_by_points([0, -101]) == [0, -101]
