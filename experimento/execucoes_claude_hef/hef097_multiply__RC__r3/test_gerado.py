import pytest
from alvo import multiply


# R1 — Produto dos algarismos das unidades (exemplos da docstring)

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_neg15_retorna_20():
    assert multiply(14, -15) == 20


# R1 — Uso de abs() sobre o resto (ramos com sinais)







# R1 — Valores-limite do algarismo das unidades (0 e 9)

def test_r1_unidade_zero_em_a_retorna_zero():
    assert multiply(10, 7) == 0


def test_r1_unidade_zero_em_b_retorna_zero():
    assert multiply(7, 20) == 0


def test_r1_ambos_unidades_zero_retorna_zero():
    assert multiply(10, 20) == 0


def test_r1_unidade_nove_nos_dois_operandos():
    assert multiply(9, 9) == 81


def test_r1_unidade_nove_com_unidade_um():
    assert multiply(19, 1) == 9


# R1 — Zero como operando (limite inferior do módulo)

def test_r1_zero_no_primeiro_operando():
    assert multiply(0, 5) == 0


def test_r1_zero_no_segundo_operando():
    assert multiply(5, 0) == 0


def test_r1_ambos_zero():
    assert multiply(0, 0) == 0


# R1 — Números de um único algarismo (o resto coincide com o próprio valor)

def test_r1_ambos_algarismo_unico():
    assert multiply(3, 4) == 12




# R1 — Números grandes: só importa o algarismo das unidades

def test_r1_inteiros_grandes_usam_apenas_unidade():
    assert multiply(123456789, 987654321) == 9


def test_r1_inteiros_grandes_negativos_usam_apenas_unidade():
    assert multiply(-123456787, -987654323) == 21  # |7| * |3|


# R1 — Multiplicação de unidades que resulta em dois dígitos

def test_r1_produto_unidades_com_dois_digitos():
    assert multiply(17, 13) == 21  # 7 * 3


def test_r1_produto_maximo_de_unidades():
    assert multiply(99, 99) == 81


# R1 — Entradas não tratadas explicitamente (fixa o comportamento atual)



def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        multiply(None, 2)


def test_r1_string_levanta_erro():
    with pytest.raises(TypeError):
        multiply("12", 3)
