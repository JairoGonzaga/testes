import pytest
from alvo import median


# R1 — Mediana de elementos da lista (exemplos da docstring)

def test_r1_docstring_exemplo_lista_impar():
    assert median([3, 1, 2, 4, 5]) == 3


def test_r1_docstring_exemplo_lista_par():
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


# R1 — Caminho ramo ímpar (len % 2 == 1)

def test_r1_ramo_impar_retorna_elemento_central_inteiro():
    assert median([1, 2, 3]) == 2


def test_r1_ramo_impar_um_elemento():
    assert median([7]) == 7


def test_r1_ramo_impar_elementos_desordenados():
    assert median([9, 1, 5, 3, 7]) == 5


def test_r1_ramo_impar_tipo_de_retorno_preserva_elemento():
    resultado = median([1.5, 2.5, 3.5])
    assert resultado == 2.5
    assert isinstance(resultado, float)


def test_r1_ramo_impar_retorna_inteiro_quando_entrada_inteira():
    resultado = median([10, 20, 30])
    assert resultado == 20
    assert isinstance(resultado, int)


# R1 — Caminho ramo par (len % 2 == 0)

def test_r1_ramo_par_dois_elementos_media_float():
    assert median([1, 3]) == 2.0


def test_r1_ramo_par_retorna_float_sempre():
    resultado = median([2, 4])
    assert isinstance(resultado, float)
    assert resultado == 3.0


def test_r1_ramo_par_quatro_elementos():
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_ramo_par_elementos_desordenados():
    assert median([4, 1, 3, 2]) == 2.5


def test_r1_ramo_par_media_de_dois_centrais_com_negativos():
    assert median([-5, -1, 1, 5]) == 0.0


def test_r1_ramo_par_media_nao_inteira():
    assert median([1, 2]) == 1.5


# R1 — Valores-limite do tamanho (len % 2 e índices len//2)

def test_r1_limite_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        median([])


def test_r1_limite_um_elemento_ramo_impar():
    assert median([42]) == 42


def test_r1_limite_dois_elementos_ramo_par():
    assert median([10, 20]) == 15.0


def test_r1_limite_tres_elementos_ramo_impar_extremos():
    assert median([0, 100, 50]) == 50


def test_r1_limite_indice_central_par_primeiro_de_dois_centrais():
    # len=4 -> l[1] e l[2] são os centrais
    assert median([10, 20, 30, 40]) == 25.0


def test_r1_limite_indice_central_impar_maior_lista():
    # len=5 -> índice 2
    assert median([1, 2, 3, 4, 5]) == 3


# R1 — Ordenação interna (sorted é aplicado, entrada não é mutada no retorno)

def test_r1_ordena_antes_de_calcular():
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_entrada_original_nao_e_alterada():
    entrada = [3, 1, 2]
    median(entrada)
    assert entrada == [3, 1, 2]


# R1 — Duplicatas e valores iguais

def test_r1_duplicatas_ramo_impar():
    assert median([2, 2, 2]) == 2


def test_r1_duplicatas_ramo_par():
    assert median([1, 1, 3, 3]) == 2.0


def test_r1_todos_iguais_ramo_par():
    assert median([5, 5, 5, 5]) == 5.0


# R1 — Tipos numéricos mistos e flutuantes

def test_r1_mistura_int_e_float_ramo_impar():
    assert median([1, 2.5, 3]) == 2.5


def test_r1_mistura_int_e_float_ramo_par():
    assert median([1, 2.5, 3, 4]) == 2.75


def test_r1_valores_negativos_ramo_impar():
    assert median([-3, -1, -2]) == -2


def test_r1_valores_grandes():
    assert median([1000000, 2000000, 3000000]) == 2000000


# R1 — Entradas inválidas (comportamento atual: não tratadas explicitamente)

def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        median(None)


def test_r1_entrada_invalida_string_com_numeros_levanta_typeerror():
    # sorted de strings funciona, mas a divisão/soma do ramo par falha
    with pytest.raises(TypeError):
        median(["a", "b"])


def test_r1_entrada_invalida_tipos_mistos_levanta_typeerror():
    with pytest.raises(TypeError):
        median([1, "2", 3])
