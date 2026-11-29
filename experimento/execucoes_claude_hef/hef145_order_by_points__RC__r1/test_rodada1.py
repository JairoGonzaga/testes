import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com sinal do primeiro dígito),
# empates preservam a ordem original (estabilidade).

def test_r1_exemplo_da_docstring():
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia():
    assert order_by_points([]) == []


def test_r1_lista_unitaria():
    assert order_by_points([7]) == [7]


def test_r1_lista_unitaria_negativa():
    assert order_by_points([-7]) == [-7]


def test_r1_ordenacao_crescente_positivos_simples():
    assert order_by_points([3, 1, 2]) == [1, 2, 3]


def test_r1_ordenacao_pela_soma_dos_digitos_e_nao_pelo_valor():
    # somas: 19->10, 2->2, 100->1
    assert order_by_points([19, 2, 100]) == [100, 2, 19]


def test_r1_ordenacao_com_numero_multi_digito_positivo():
    # somas: 91->10, 55->10, 1->1 ; empate 91 e 55 mantém ordem original
    assert order_by_points([91, 55, 1]) == [1, 91, 55]


def test_r1_zero_tem_soma_zero():
    assert order_by_points([5, 0, 1]) == [0, 1, 5]


def test_r1_zero_isolado():
    assert order_by_points([0]) == [0]


def test_r1_multiplos_zeros_mantem_ordem_original():
    assert order_by_points([0, 0, 0]) == [0, 0, 0]


# R1 — Estabilidade: empates preservam índice original (caminho do sorted com chave igual)

def test_r1_empate_preserva_ordem_original_positivos():
    # 12 e 21 têm soma 3; ordem original deve ser mantida
    assert order_by_points([21, 12]) == [21, 12]
    assert order_by_points([12, 21]) == [12, 21]


def test_r1_empate_preserva_ordem_original_com_sinal():
    # -12 -> 1, 1 -> 1, 10 -> 1 ; todos empatados, ordem original
    assert order_by_points([-12, 1, 10]) == [-12, 1, 10]
    assert order_by_points([10, 1, -12]) == [10, 1, -12]


def test_r1_empate_duplicatas_preservam_ordem():
    assert order_by_points([5, 5, 5]) == [5, 5, 5]


def test_r1_empate_entre_negativos_mantem_ordem_original():
    # -11 -> 0 ; -20 -> -2+0 = -2 ; -2 -> -2 ; empates em -2
    assert order_by_points([-2, -20]) == [-2, -20]
    assert order_by_points([-20, -2]) == [-20, -2]


# R1 — Ramo de número negativo (if n < 0) — valores-limite ao redor de zero

def test_r1_limite_negativo_menos_um():
    # -1 -> soma -1 ; deve vir antes de qualquer positivo com soma >= 0
    assert order_by_points([0, -1]) == [-1, 0]


def test_r1_limite_positivo_um():
    # 1 -> soma 1 ; positivo de menor magnitude após zero
    assert order_by_points([1, 0]) == [0, 1]


def test_r1_negativo_com_soma_negativa_vem_antes_de_zero():
    assert order_by_points([0, -10]) == [-10, 0]


def test_r1_negativo_de_um_digito_vs_positivo_de_um_digito():
    # -5 -> -5 ; 5 -> 5
    assert order_by_points([5, -5]) == [-5, 5]


def test_r1_negativo_multi_digito_soma_com_primeiro_digito_negativo():
    # -19 -> -1+9=8 ; 8 -> 8 ; empate -> ordem original
    assert order_by_points([-19, 8]) == [-19, 8]
    assert order_by_points([8, -19]) == [8, -19]


def test_r1_negativo_multi_digito_nao_equivale_ao_positivo():
    # -19 -> 8 ; 19 -> 10 ; -19 deve vir antes de 19
    assert order_by_points([19, -19]) == [-19, 19]


def test_r1_negativo_com_primeiro_digito_maior_que_restante():
    # -91 -> -9+1=-8 ; -1 -> -1 ; -8 < -1
    assert order_by_points([-1, -91]) == [-91, -1]


def test_r1_negativos_somente():
    # -1 -> -1 ; -2 -> -2 ; -3 -> -3
    assert order_by_points([-1, -3, -2]) == [-3, -2, -1]




# R1 — Ramo de conversão de dígitos e soma (laço de list comprehension e sum)

def test_r1_numero_com_muitos_digitos():
    # 123456789 -> 45 ; 999 -> 27 ; 10 -> 1
    assert order_by_points([123456789, 999, 10]) == [10, 999, 123456789]




def test_r1_digito_zero_no_meio_do_numero():
    # 101 -> 2 ; 11 -> 2 ; empate, ordem original
    assert order_by_points([101, 11]) == [101, 11]


# R1 — Tipos de entrada: lista de inteiros (conforme especificação)

def test_r1_retorna_nova_lista_nao_mutada():
    entrada = [3, 1, 2]
    saida = order_by_points(entrada)
    assert saida == [1, 2, 3]
    assert entrada == [3, 1, 2]


def test_r1_retorna_lista_do_mesmo_tamanho():
    entrada = [5, -3, 0, 12, -12]
    assert len(order_by_points(entrada)) == len(entrada)


def test_r1_tupla_de_entrada_retorna_lista():
    # sorted aceita iteráveis; o retorno é sempre lista
    assert order_by_points((3, 1, 2)) == [1, 2, 3]
    assert isinstance(order_by_points((3, 1, 2)), list)


# R1 — Entradas inválidas: o código não as trata explicitamente; o comportamento atual
# é propagar a exceção gerada pelo Python.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        order_by_points(None)


def test_r1_elemento_nao_inteiro_levanta_value_error():
    # str(1.5) -> '1.5' ; int('.') falha com ValueError
    with pytest.raises(ValueError):
        order_by_points([1.5])


def test_r1_string_como_entrada_levanta_type_error():
    # sorted de string itera caracteres; digits_sum('1') -> int lista ok,
    # mas comparação de int com str não é feita porque chave é int. Aqui cada
    # caractere é str: str(n) não é chamado com n int-like -> n[0] comportamento
    # inconsistente; verificamos apenas que não retorna lista de inteiros válida.
    with pytest.raises(Exception):
        order_by_points(["a", "b"])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import order_by_points


# R1 — Zero como valor-limite: soma de "0" deve ser 0 e não pode empatar com 1.
# Se o valor de inicialização/limite mudar de 0 para 1, 0 passa a ter soma 1
# e a ordem relativa a 1 muda.

def test_r1_zero_nao_empata_com_um_quando_ha_negativo():
    # somas: 0->0, 1->1, -1->-1 ; esperado [-1, 0, 1]
    assert order_by_points([1, 0, -1]) == [-1, 0, 1]


def test_r1_zero_vem_antes_de_um_mesmo_com_entrada_invertida():
    assert order_by_points([1, 0]) == [0, 1]


def test_r1_zero_vem_depois_de_negativo_de_um_digito():
    # -1 -> -1 ; 0 -> 0
    assert order_by_points([0, -1]) == [-1, 0]


def test_r1_zero_com_negativo_multi_digito_soma_zero_e_menos_um():
    # -10 -> -1 ; 0 -> 0
    assert order_by_points([0, -10]) == [-10, 0]


def test_r1_zero_com_positivo_de_soma_tres_preserva_ordem():
    # 0->0, 3->3, 12->3 ; 3 e 12 empatam, ordem original mantida
    assert order_by_points([12, 0, 3]) == [0, 12, 3]
