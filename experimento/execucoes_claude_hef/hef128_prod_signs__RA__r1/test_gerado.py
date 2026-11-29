import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 — Retorna soma dos módulos multiplicada pelo produto dos sinais
#      (1, -1 ou 0). Retorna None para lista vazia.
# ---------------------------------------------------------------------------

# Caminho: `if not arr` verdadeiro (lista vazia) -> None
def test_r1_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# Caminho: `if not arr` falso (lista não vazia)
def test_r1_lista_nao_vazia_nao_retorna_none():
    assert prod_signs([1]) is not None


# Exemplo da docstring
def test_r1_exemplo_docstring_mistura_sinais():
    assert prod_signs([1, 2, 2, -4]) == -9


# Exemplo da docstring com zero
def test_r1_exemplo_docstring_com_zero():
    assert prod_signs([0, 1]) == 0


# Caminho: `0 in arr` verdadeiro -> prod = 0
def test_r1_zero_presente_resulta_em_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_no_meio_da_lista_resulta_em_zero():
    assert prod_signs([3, 0, -5, 2]) == 0


def test_r1_multiplos_zeros_resultam_em_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_zero_com_negativos_resulta_em_zero():
    assert prod_signs([-1, -2, 0, -3]) == 0


# Caminho: `0 in arr` falso -> prod = (-1) ** quantidade_negativos
def test_r1_sem_zero_sem_negativos_sinal_positivo():
    # prod = (-1)**0 = 1 ; soma = 1 + 2 + 3 = 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_um_negativo_sinal_negativo():
    # prod = (-1)**1 = -1 ; soma = 1 + 2 + 4 = 7
    assert prod_signs([1, 2, -4]) == -7


def test_r1_dois_negativos_sinal_positivo():
    # prod = (-1)**2 = 1 ; soma = 1 + 2 + 4 + 3 = 10
    assert prod_signs([-1, 2, -4, 3]) == 10


def test_r1_tres_negativos_sinal_negativo():
    # prod = (-1)**3 = -1 ; soma = 1 + 2 + 3 = 6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_quatro_negativos_sinal_positivo():
    # prod = (-1)**4 = 1 ; soma = 1+1+1+1 = 4
    assert prod_signs([-1, -1, -1, -1]) == 4


# Caminho: filter(lambda x: x < 0) — limite exato em zero (não é negativo)
def test_r1_limite_zero_nao_conta_como_negativo_sem_zero_na_lista():
    # Sem zero na lista, todos x>=0 positivos => nenhum negativo
    assert prod_signs([1, 1]) == 2


# Caminho: lambda x: x < 0 — limite imediatamente abaixo de zero (-1)
def test_r1_limite_menos_um_conta_como_negativo():
    # prod = (-1)**1 = -1 ; soma = 1 => -1
    assert prod_signs([-1]) == -1


# Caminho: abs(i) — valor absoluto em diferentes magnitudes
def test_r1_magnitude_usa_valor_absoluto_negativo():
    # prod = -1 ; soma = |-10| = 10 => -10
    assert prod_signs([-10]) == -10


def test_r1_magnitude_grande_positiva():
    assert prod_signs([1000]) == 1000


def test_r1_magnitudes_mistas():
    # prod = (-1)**2 = 1 ; soma = 5 + 7 + 9 + 11 = 32
    assert prod_signs([-5, 7, -9, 11]) == 32


# Elemento único positivo
def test_r1_elemento_unico_positivo():
    assert prod_signs([5]) == 5


# Elemento único zero
def test_r1_elemento_unico_zero():
    assert prod_signs([0]) == 0


# Elemento único negativo com magnitude 1
def test_r1_elemento_unico_negativo_magnitude_um():
    assert prod_signs([-1]) == -1


# Lista com um zero e apenas valores positivos (ramo do zero prevalece)
def test_r1_zero_com_apenas_positivos_retorna_zero():
    assert prod_signs([4, 0, 6]) == 0


# Entradas inválidas: tipos não numéricos não são tratados pela regra;
# documenta-se o comportamento atual (lista vazia de outros tipos -> None)
def test_r1_tupla_vazia_retorna_none():
    assert prod_signs(()) is None


def test_r1_zero_inteiro_como_float_tratado_como_zero():
    # 0.0 == 0 é True em `0 in arr`, portanto ramo do zero
    assert prod_signs([0.0, 3]) == 0


def test_r1_floats_negativos_contados_como_negativos():
    # prod = (-1)**1 = -1 ; soma = |-2.5| + |1.5| = 4.0 => -4.0
    assert prod_signs([-2.5, 1.5]) == -4.0
