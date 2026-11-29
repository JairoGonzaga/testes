import pytest
from alvo import unique_digits


# R1: retorna lista ordenada crescente dos elementos sem nenhum dígito par


def test_r1_exemplo_docstring_primeiro():
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_segundo():
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_elementos_validos():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


def test_r1_todos_elementos_invalidos():
    assert unique_digits([2, 4, 6, 8, 10]) == []


def test_r1_um_unico_elemento_valido():
    assert unique_digits([11]) == [11]


def test_r1_um_unico_elemento_invalido():
    assert unique_digits([12]) == []


def test_r1_ordenacao_crescente_com_entrada_desordenada():
    assert unique_digits([333, 1, 55, 11, 3]) == [1, 3, 11, 55, 333]


def test_r1_ordenacao_numerica_nao_lexicografica():
    # Ordenação lexicográfica daria [1, 11, 3]; numérica deve dar [1, 3, 11]
    assert unique_digits([11, 3, 1]) == [1, 3, 11]


def test_r1_duplicatas_sao_mantidas():
    assert unique_digits([1, 1, 3, 3]) == [1, 1, 3, 3]


def test_r1_duplicatas_mistas_com_invalidos():
    assert unique_digits([2, 1, 2, 1]) == [1, 1]


def test_r1_ordem_original_nao_muda_entrada():
    entrada = [33, 1, 15]
    unique_digits(entrada)
    assert entrada == [33, 1, 15]


def test_r1_retorna_nova_lista():
    entrada = [1, 3]
    resultado = unique_digits(entrada)
    assert resultado is not entrada


# Valores-limite do dígito: fronteira entre ímpar e par (0 e 1 / 8 e 9)


def test_r1_limite_digito_zero_invalida():
    assert unique_digits([0]) == []


def test_r1_limite_digito_um_valida():
    assert unique_digits([1]) == [1]


def test_r1_limite_digito_oito_invalida():
    assert unique_digits([8]) == []


def test_r1_limite_digito_nove_valida():
    assert unique_digits([9]) == [9]


def test_r1_limite_digito_par_no_final_invalida():
    assert unique_digits([13]) == [13]
    assert unique_digits([14]) == []


def test_r1_limite_digito_par_no_inicio_invalida():
    assert unique_digits([41]) == [41]
    assert unique_digits([42]) == []


def test_r1_limite_um_digito_par_entre_impares_invalida():
    assert unique_digits([131]) == [131]
    assert unique_digits([132]) == []


def test_r1_limite_zero_no_meio_invalida():
    assert unique_digits([101]) == []


def test_r1_limite_apenas_ultimo_digito_par_invalida():
    assert unique_digits([1357]) == [1357]
    assert unique_digits([1358]) == []


def test_r1_limite_apenas_primeiro_digito_par_invalida():
    assert unique_digits([8135]) == []
    assert unique_digits([9135]) == [9135]


def test_r1_numero_de_um_digito_impar_maximo():
    assert unique_digits([9]) == [9]


def test_r1_numero_de_um_digito_par_maximo():
    assert unique_digits([8]) == []


# Entradas grandes e casos de borda numéricos


def test_r1_numero_grande_todos_impares():
    assert unique_digits([13579135791357913579]) == [13579135791357913579]


def test_r1_numero_grande_com_um_par():
    assert unique_digits([13579135791357913570]) == []


def test_r1_lista_grande_mista():
    entrada = list(range(1, 200))
    esperado = [n for n in entrada if all(int(c) % 2 == 1 for c in str(n))]
    assert unique_digits(entrada) == esperado


# Entradas inválidas (o código atual não valida: comportamento fixado)


def test_r1_entrada_nao_lista_levanta_erro():
    with pytest.raises(TypeError):
        unique_digits(15)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        unique_digits(None)


def test_r1_negativo_com_sinal_levanta_erro():
    # str(-15) == "-15"; int("-") levanta ValueError
    with pytest.raises(ValueError):
        unique_digits([-15])


def test_r1_elemento_nao_inteiro_levanta_erro():
    with pytest.raises(ValueError):
        unique_digits([1.5])


def test_r1_elemento_string_numerica_levanta_erro_ou_ignora():
    # str("13") é aceito pela conversão: int(c) para cada caractere funciona
    assert unique_digits(["13", "2"]) == ["13"]


def test_r1_elemento_string_nao_numerica_levanta_erro():
    with pytest.raises(ValueError):
        unique_digits(["abc"])


def test_r1_lista_com_tipos_mistos_levanta_erro_na_ordenacao():
    with pytest.raises(TypeError):
        unique_digits([1, "3"])
