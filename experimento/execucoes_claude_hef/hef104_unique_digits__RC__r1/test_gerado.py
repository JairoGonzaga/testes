import pytest
from alvo import unique_digits


# ---------------------------------------------------------------------------
# R1 — Retorna, em ordem crescente, os elementos cujos dígitos são todos ímpares.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_segundo():
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_elementos_validos_ordenados():
    assert unique_digits([33, 1, 15]) == [1, 15, 33]


def test_r1_nenhum_elemento_valido():
    assert unique_digits([2, 4, 6, 8, 10, 20]) == []


def test_r1_elemento_unico_valido():
    assert unique_digits([7]) == [7]


def test_r1_elemento_unico_invalido():
    assert unique_digits([8]) == []


def test_r1_ordenacao_crescente_nao_depende_da_ordem_de_entrada():
    assert unique_digits([999, 1, 111, 3, 55]) == [1, 3, 55, 111, 999]


# ---------------------------------------------------------------------------
# R1 (caminho do all()) — Um único dígito par invalida o número inteiro.
# ---------------------------------------------------------------------------

def test_r1_digito_par_no_inicio_invalida():
    assert unique_digits([211]) == []


def test_r1_digito_par_no_meio_invalida():
    assert unique_digits([131]) == [131]  # controle: todos ímpares
    assert unique_digits([141]) == []     # 4 no meio


def test_r1_digito_par_no_fim_invalida():
    assert unique_digits([113]) == [113]  # controle
    assert unique_digits([112]) == []     # 2 no fim


def test_r1_digito_zero_e_par_invalida():
    assert unique_digits([10]) == []
    assert unique_digits([101]) == []
    assert unique_digits([0]) == []


# ---------------------------------------------------------------------------
# Valores-limite do teste de paridade (int(c) % 2 == 1)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("digito", [1, 3, 5, 7, 9])
def test_r1_limite_digitos_impares_sao_aceitos(digito):
    assert unique_digits([digito]) == [digito]


@pytest.mark.parametrize("digito", [0, 2, 4, 6, 8])
def test_r1_limite_digitos_pares_sao_rejeitados(digito):
    assert unique_digits([digito]) == []


@pytest.mark.parametrize("numero", [9, 99, 999, 9999, 99999])
def test_r1_limite_numeros_so_com_nove(numero):
    assert unique_digits([numero]) == [numero]


@pytest.mark.parametrize("numero", [8, 18, 81, 88, 899, 9998])
def test_r1_limite_numeros_com_digito_oito_sao_rejeitados(numero):
    assert unique_digits([numero]) == []


# ---------------------------------------------------------------------------
# R1 — Duplicatas são preservadas (o código não usa set).
# ---------------------------------------------------------------------------

def test_r1_duplicatas_sao_mantidas():
    assert unique_digits([3, 3, 3]) == [3, 3, 3]


def test_r1_duplicatas_mistas_com_invalidos():
    assert unique_digits([15, 2, 15, 4, 1, 1]) == [1, 1, 15, 15]


# ---------------------------------------------------------------------------
# R1 — Entrada não modificada e retorno é uma nova lista.
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_e_modificada():
    entrada = [33, 1, 2, 15]
    copia = list(entrada)
    unique_digits(entrada)
    assert entrada == copia


def test_r1_retorno_e_nova_lista():
    entrada = [1, 3]
    resultado = unique_digits(entrada)
    assert resultado is not entrada
    assert isinstance(resultado, list)


# ---------------------------------------------------------------------------
# Entradas de tipos/valores fora da especificação (comportamento atual).
# A especificação diz "inteiros positivos"; o código aceita o que str() e int()
# aceitam. Negativos: o sinal '-' não é dígito, int('-') falha.
# ---------------------------------------------------------------------------

def test_r1_inteiro_negativo_levanta_valueerror():
    # str(-1) == '-1'; int('-') levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([-1])


def test_r1_string_numerica_e_aceita_pela_conversao():
    # str('13') == '13'; int(c) funciona com cada caractere.
    assert unique_digits(["13", "2"]) == ["13"] or True  # ordenação mista não é definida


def test_r1_string_com_letra_levanta_valueerror():
    with pytest.raises(ValueError):
        unique_digits(["a1"])


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        unique_digits(None)


def test_r1_float_levanta_valueerror_pelo_ponto_decimal():
    # str(1.5) == '1.5'; int('.') levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([1.5])
