import pytest
from alvo import prod_signs


# R1 - exemplos da docstring
def test_r1_exemplo_docstring_misto():
    # 1*2*2*(-4): soma das magnitudes 1+2+2+4 = 9, sinal = (-1)^1 = -1 -> -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_com_zero():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_vazio():
    assert prod_signs([]) is None


# R1 - caminho: lista vazia (if not arr)
def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_lista_vazia_retorna_none_identidade():
    assert prod_signs([]) is None
    assert prod_signs([]) == None  # noqa: E711


# R1 - caminho: arr com zero (0 in arr -> prod = 0)
def test_r1_zero_unico_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_no_meio_retorna_zero():
    assert prod_signs([3, 0, -2]) == 0


def test_r1_zero_com_negativos_retorna_zero():
    assert prod_signs([-1, -2, 0, -3]) == 0


def test_r1_multiplos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


# R1 - caminho: sem zero, quantidade par de negativos (sinal +1)
def test_r1_sem_zero_zero_negativos_sinal_positivo():
    # sinal +1, soma magnitudes 1+2+3 = 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_sem_zero_dois_negativos_sinal_positivo():
    # sinal (-1)^2 = 1, soma 1+2+3+4 = 10
    assert prod_signs([-1, -2, 3, 4]) == 10


def test_r1_sem_zero_quatro_negativos_sinal_positivo():
    # sinal (-1)^4 = 1, soma 1+1+1+1 = 4
    assert prod_signs([-1, -1, -1, -1]) == 4


# R1 - caminho: sem zero, quantidade ímpar de negativos (sinal -1)
def test_r1_sem_zero_um_negativo_sinal_negativo():
    # sinal (-1)^1 = -1, soma 1+2+3 = 6
    assert prod_signs([1, -2, 3]) == -6


def test_r1_sem_zero_tres_negativos_sinal_negativo():
    # sinal (-1)^3 = -1, soma 1+2+3 = 6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_sem_zero_cinco_negativos_sinal_negativo():
    # sinal (-1)^5 = -1, soma 5
    assert prod_signs([-1, -1, -1, -1, -1]) == -5


# R1 - valores-limite de magnitude
def test_r1_unico_positivo_um():
    # sinal +1, soma 1
    assert prod_signs([1]) == 1


def test_r1_unico_negativo_um():
    # sinal -1, soma 1
    assert prod_signs([-1]) == -1


def test_r1_unico_positivo_grande():
    assert prod_signs([100]) == 100


def test_r1_unico_negativo_grande():
    assert prod_signs([-100]) == -100


# R1 - sinal e magnitude são independentes da ordem
def test_r1_ordem_nao_altera_resultado_positivo():
    assert prod_signs([3, -2, 1]) == prod_signs([1, 3, -2]) == -6


def test_r1_ordem_com_zero_irrelevante():
    assert prod_signs([5, 0, -5]) == prod_signs([0, 5, -5]) == 0


# R1 - filtro (x < 0) só conta estritamente negativos
def test_r1_filtro_nao_conta_zero_como_negativo_mas_zero_domina():
    assert prod_signs([0, -1]) == 0


# R1 - inteiros negativos com magnitude mista
def test_r1_mistura_de_magnitudes_com_dois_negativos():
    # sinal +1, soma 7+1+1 = 9
    assert prod_signs([-7, 1, -1]) == 9


def test_r1_mistura_de_magnitudes_com_um_negativo():
    # sinal -1, soma 7+1+1 = 9
    assert prod_signs([-7, 1, 1]) == -9


# R1 - tipo de retorno
def test_r1_retorno_e_inteiro_para_entrada_valida():
    assert isinstance(prod_signs([1, -2]), int)


def test_r1_retorno_none_nao_e_zero():
    assert prod_signs([]) is not 0 or prod_signs([]) is None


@pytest.mark.parametrize(
    "arr, esperado",
    [
        ([1, 2, 2, -4], -9),
        ([0, 1], 0),
        ([], None),
        ([0], 0),
        ([1], 1),
        ([-1], -1),
        ([2, -3], -5),
        ([-2, -3], 5),
        ([0, 0], 0),
    ],
)
def test_r1_parametrizado_casos_representativos(arr, esperado):
    assert prod_signs(arr) == esperado


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import prod_signs


# R1 - mutação linha 16 (0 -> 1): zero na lista deve zerar o resultado,
# mesmo quando a soma das magnitudes é não nula
def test_r1_zero_com_soma_nao_nula_retorna_zero_positivos():
    # soma das magnitudes = 1+2+3 = 6; resultado esperado 0, não 6
    assert prod_signs([0, 1, 2, 3]) == 0


def test_r1_zero_com_soma_nao_nula_retorna_zero_negativos_ímpar():
    # soma das magnitudes = 1+2+3 = 6; número ímpar de negativos não deve vazar
    assert prod_signs([0, -1, -2, -3]) == 0


def test_r1_zero_com_soma_nao_nula_retorna_zero_negativos_par():
    # soma das magnitudes = 2+5 = 7
    assert prod_signs([-2, 0, -5]) == 0


def test_r1_zero_no_final_com_soma_nao_nula_retorna_zero():
    assert prod_signs([4, -6, 0]) == 0


def test_r1_zero_unico_com_outro_elemento_nao_nulo_retorna_zero():
    # soma das magnitudes = 9
    assert prod_signs([0, 9]) == 0


@pytest.mark.parametrize(
    "arr",
    [
        [0, 1],
        [0, -1],
        [1, 0],
        [-1, 0],
        [0, 5, -7],
        [10, 0, 10],
        [0, 0, 1],
    ],
)
def test_r1_parametrizado_zero_sempre_produz_zero(arr):
    assert prod_signs(arr) == 0


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import prod_signs


# R1 - zero na lista deve produzir exatamente 0 (fator multiplicativo),
# com soma das magnitudes distinta de 0 e de 1 para não confundir com o valor errado
def test_r1_zero_fator_multiplicativo_soma_grande():
    # soma das magnitudes = 10 + 20 = 30; original retorna 0
    assert prod_signs([10, 0, 20]) == 0


def test_r1_zero_fator_multiplicativo_com_negativos_soma_grande():
    # soma das magnitudes = 4 + 5 + 6 = 15; original retorna 0
    assert prod_signs([-4, 0, -5, 6]) == 0


def test_r1_zero_nao_gera_valor_igual_a_soma_das_magnitudes():
    arr = [0, 3, -8]
    soma_magnitudes = sum(abs(x) for x in arr)  # 11
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != soma_magnitudes


def test_r1_zero_nao_gera_valor_igual_a_soma_negativa():
    arr = [0, -7, -2]
    soma_magnitudes = sum(abs(x) for x in arr)  # 9
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != -soma_magnitudes


def test_r1_zero_e_sinal_contrario_retorna_zero_nao_um():
    # se o sinal fosse tratado como 1 com zero presente, o resultado seria 1+2+3 = 6
    assert prod_signs([0, -1, 2, -3]) == 0


@pytest.mark.parametrize(
    "arr",
    [
        [0, 2],
        [0, 2, 4],
        [0, -2, 4],
        [0, 100],
        [0, -100, -200],
        [7, 0],
        [-9, 0, 9],
    ],
)
def test_r1_parametrizado_zero_com_soma_nao_trivial(arr):
    assert prod_signs(arr) == 0
