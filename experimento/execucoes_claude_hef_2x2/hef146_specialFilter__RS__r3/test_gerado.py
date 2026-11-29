"""Testes de regressão para specialFilter.

Fixam o comportamento atual da função (em produção). Qualquer mudança que
altere o resultado para essas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 — Contar elementos > 10 cujo primeiro e último dígito são ímpares
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    # Exemplo da docstring: [15, -73, 14, -15] => 1
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_segundo():
    # Exemplo da docstring: [33, -2, -3, 45, 21, 109] => 2
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_r1_lista_vazia_retorna_zero():
    # Caminho: laço não executa, retorno inicial count = 0
    assert specialFilter([]) == 0


def test_r1_lista_com_um_elemento_valido():
    assert specialFilter([11]) == 1


def test_r1_todos_elementos_validos_contados():
    # 11, 13, 15, 17, 19 -> primeiro e último dígito ímpares, > 10
    assert specialFilter([11, 13, 15, 17, 19]) == 5


def test_r1_elementos_repetidos_sao_contados_cada_um():
    assert specialFilter([11, 11, 11]) == 3


def test_r1_ordem_nao_altera_contagem():
    assert specialFilter([109, 33, 15]) == specialFilter([15, 33, 109]) == 3


# ---------------------------------------------------------------------------
# R1 — Condição num > 10 (valores-limite do lado "maior que")
# ---------------------------------------------------------------------------

def test_r1_limite_10_nao_conta_mesmo_com_digitos_impares():
    # 10 não é > 10; primeiro dígito 1 e último 0 (par) de qualquer forma
    assert specialFilter([10]) == 0


def test_r1_limite_11_conta():
    # 11 é o menor valor > 10 com primeiro e último dígito ímpares
    assert specialFilter([11]) == 1


def test_r1_limite_9_nao_conta():
    # 9 tem dígitos ímpares, mas não é > 10
    assert specialFilter([9]) == 0


def test_r1_limite_1_nao_conta():
    assert specialFilter([1]) == 0


def test_r1_negativos_nunca_contam():
    # Negativos são <= 10, logo nunca são contados (mesmo com dígitos ímpares)
    assert specialFilter([-11, -33, -99, -1]) == 0


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Primeiro dígito deve ser ímpar (1, 3, 5, 7, 9)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("primeiro_par", [2, 4, 6, 8])
def test_r1_primeiro_digito_par_nao_conta(primeiro_par):
    # Último dígito 1 (ímpar), primeiro dígito par
    num = int(f"{primeiro_par}1")  # 21, 41, 61, 81
    assert specialFilter([num]) == 0


@pytest.mark.parametrize("primeiro_impar", [1, 3, 5, 7, 9])
def test_r1_primeiro_digito_impar_conta(primeiro_impar):
    num = int(f"{primeiro_impar}1")  # 11, 31, 51, 71, 91
    assert specialFilter([num]) == 1


def test_r1_primeiro_digito_zero_nao_ocorre_em_inteiro_positivo_valido():
    # Número com primeiro dígito par e último ímpar, grande
    assert specialFilter([201]) == 0


# ---------------------------------------------------------------------------
# R1 — Último dígito deve ser ímpar (1, 3, 5, 7, 9)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("ultimo_par", [0, 2, 4, 6, 8])
def test_r1_ultimo_digito_par_nao_conta(ultimo_par):
    num = int(f"1{ultimo_par}")  # 10 (não > 10), 12, 14, 16, 18
    if num > 10:
        assert specialFilter([num]) == 0
    else:
        assert specialFilter([num]) == 0


@pytest.mark.parametrize("ultimo_impar", [1, 3, 5, 7, 9])
def test_r1_ultimo_digito_impar_conta(ultimo_impar):
    num = int(f"1{ultimo_impar}")  # 11, 13, 15, 17, 19
    assert specialFilter([num]) == 1


def test_r1_ultimo_digito_zero_em_multiplo_de_dez_nao_conta():
    assert specialFilter([20, 100, 1000]) == 0


# ---------------------------------------------------------------------------
# R1 — Ambos primeiro e último dígitos ímpares (combinações)
# ---------------------------------------------------------------------------

def test_r1_primeiro_par_ultimo_impar_nao_conta():
    assert specialFilter([24]) == 0  # 2 par, 4 par -> nenhum ímpar
    assert specialFilter([21]) == 0  # primeiro par, último ímpar


def test_r1_primeiro_impar_ultimo_par_nao_conta():
    assert specialFilter([12]) == 0  # primeiro ímpar, último par


def test_r1_ambos_pares_nao_conta():
    assert specialFilter([24, 46, 88]) == 0


def test_r1_ambos_impares_conta():
    assert specialFilter([13, 35, 57, 79, 91]) == 5


# ---------------------------------------------------------------------------
# R1 — Números de um dígito e de múltiplos dígitos
# ---------------------------------------------------------------------------

def test_r1_um_digito_nunca_conta_pois_nao_maior_que_dez():
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_dois_digitos_limite_superior():
    assert specialFilter([99]) == 1


def test_r1_tres_digitos_primeiro_e_ultimo_impares():
    assert specialFilter([135, 357, 979]) == 3


def test_r1_tres_digitos_meio_par_nao_afeta():
    # Dígito do meio é ignorado pela regra
    assert specialFilter([204, 1]) == 0  # 204: primeiro 2 par
    assert specialFilter([303]) == 1      # 303: meio par, mas 3 e 3 ímpares


def test_r1_quatro_digitos_ambos_impares():
    assert specialFilter([1001, 1111]) == 2


# ---------------------------------------------------------------------------
# R1 — Entradas mistas e filtragem parcial
# ---------------------------------------------------------------------------

def test_r1_mistura_valida_e_invalida():
    # 11 ok; 12 último par; 21 primeiro par; 33 ok; 10 não > 10; -11 negativo
    assert specialFilter([11, 12, 21, 33, 10, -11]) == 2


def test_r1_apenas_um_elemento_de_varios_valido():
    assert specialFilter([2, 4, 6, 8, 11, 10, 0]) == 1


# ---------------------------------------------------------------------------
# Entradas inválidas / comportamento de tipo (fixado como está hoje)
# ---------------------------------------------------------------------------

def test_r1_float_lanca_valueerror_pela_conversao_str_int():
    # str(11.5) = "11.5", último caractere "5" ok, mas int("."), etc.
    # Fixa o comportamento atual: float com '.' quebra na conversão do dígito.
    with pytest.raises(ValueError):
        specialFilter([11.5])


def test_r1_float_inteiro_valor_quebra_por_str_ponto_zero():
    # str(11.0) = "11.0"; último caractere "0" é par -> não conta, sem erro
    assert specialFilter([11.0]) == 0


def test_r1_none_na_lista_lanca_erro():
    # Comparação None > 10 lança TypeError
    with pytest.raises(TypeError):
        specialFilter([None])


def test_r1_string_na_lista_lanca_erro():
    with pytest.raises(TypeError):
        specialFilter(["11"])


def test_r1_nums_none_lanca_erro():
    with pytest.raises(TypeError):
        specialFilter(None)
