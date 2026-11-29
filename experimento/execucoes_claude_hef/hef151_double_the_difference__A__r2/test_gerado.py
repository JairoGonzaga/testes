import pytest
from alvo import double_the_difference


# R1 — Soma dos quadrados dos números ímpares, ignorando negativos e não inteiros.

def test_r1_exemplo_da_docstring_mistura_de_pares_e_impares():
    # double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 == 10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_apenas_negativos_e_zero_retorna_zero():
    # double_the_difference([-1, -2, 0]) == 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_ignora_pares_negativos_e_soma_quadrado_do_impar_positivo():
    # double_the_difference([9, -2]) == 81
    assert double_the_difference([9, -2]) == 81


def test_r1_lista_com_apenas_zero_retorna_zero():
    # double_the_difference([0]) == 0
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    # Se a lista de entrada estiver vazia, retornar 0.
    assert double_the_difference([]) == 0


def test_r1_um_unico_impar_positivo_retorna_seu_quadrado():
    # Caso mínimo: [1] -> 1^2 = 1
    assert double_the_difference([1]) == 1


def test_r1_impar_negativo_e_ignorado():
    # -1 é negativo e ímpar: deve ser ignorado.
    assert double_the_difference([-1]) == 0


def test_r1_somente_pares_positivos_retorna_zero():
    # Pares positivos não são ímpares, logo não contribuem.
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_r1_soma_de_varios_impares_positivos():
    # 1^2 + 3^2 + 5^2 = 1 + 9 + 25 = 35
    assert double_the_difference([1, 3, 5]) == 35


def test_r1_ignora_negativos_impares_em_lista_mista():
    # Apenas 3 (positivo ímpar) contribui: 3^2 = 9
    assert double_the_difference([-3, 3, -5]) == 9


def test_r1_ignora_nao_inteiros_decimais():
    # Não inteiros devem ser ignorados; 1.5 e 2.5 não entram na soma.
    assert double_the_difference([1.5, 2.5, 3]) == 9


def test_r1_ignora_float_que_representa_impar_inteiro():
    # Mesmo valor ímpar, mas como float ainda pode ser considerado não inteiro.
    # Regra: "not integers" é ignorado. 3.0 é float, logo não é inteiro estrito.
    assert double_the_difference([3.0]) == 0


def test_r1_ignora_nao_inteiros_mesmo_com_valor_impar_proximo():
    # 1.1 não é inteiro; 3 é inteiro ímpar -> 9
    assert double_the_difference([1.1, 3]) == 9


def test_r1_lista_com_valores_grandes_ímpares():
    # 999^2 = 998001
    assert double_the_difference([999]) == 998001


def test_r1_resultado_independe_da_ordem_dos_elementos():
    assert double_the_difference([3, 1, 5]) == double_the_difference([1, 5, 3]) == 35


def test_r1_repeticoes_de_impares_sao_somadas():
    # Cada ocorrência conta: 3^2 + 3^2 = 18
    assert double_the_difference([3, 3]) == 18
