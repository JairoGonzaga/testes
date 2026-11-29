import pytest
from alvo import median


# ---------------------------------------------------------------------------
# R1 — Mediana de elementos de uma lista (comportamento da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_impar():
    # Exemplo da docstring: lista de tamanho ímpar retorna o elemento do meio (int)
    assert median([3, 1, 2, 4, 5]) == 3




# ---------------------------------------------------------------------------
# R1 — Caminho ímpar (len % 2 == 1) e índice len // 2
# ---------------------------------------------------------------------------

def test_r1_impar_um_elemento():
    # Menor tamanho ímpar: o próprio elemento
    assert median([7]) == 7


def test_r1_impar_tres_elementos():
    assert median([1, 2, 3]) == 2


def test_r1_impar_tres_elementos_desordenados():
    assert median([3, 1, 2]) == 2


def test_r1_impar_cinco_elementos_retorna_int():
    result = median([3, 1, 2, 4, 5])
    assert result == 3
    assert isinstance(result, int)


def test_r1_impar_elemento_minimo_na_primeira_posicao():
    # Mediana não deve depender da ordem de entrada
    assert median([1, 5, 9, 7, 3]) == 5


def test_r1_impar_com_negativos():
    assert median([-5, -1, -3]) == -3


def test_r1_impar_com_duplicados():
    assert median([2, 2, 2]) == 2


def test_r1_impar_com_floats_retorna_elemento_original():
    # No ramo ímpar o valor é devolvido sem divisão: continua float
    result = median([1.5, 3.5, 2.5])
    assert result == 2.5
    assert isinstance(result, float)


def test_r1_impar_misto_int_float_retorna_elemento_original():
    result = median([1, 2.5, 3])
    assert result == 2.5


# ---------------------------------------------------------------------------
# R1 — Caminho par (len % 2 == 0) e média dos dois centrais / 2.0
# ---------------------------------------------------------------------------

def test_r1_par_dois_elementos():
    # Menor tamanho par: média dos dois elementos
    assert median([1, 2]) == 1.5


def test_r1_par_dois_elementos_desordenados():
    assert median([2, 1]) == 1.5


def test_r1_par_sempre_retorna_float():
    # Divisão por 2.0 faz o resultado ser float mesmo com inteiros
    result = median([2, 4])
    assert result == 3.0
    assert isinstance(result, float)


def test_r1_par_quatro_elementos():
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_par_com_negativos():
    assert median([-4, -2, -6, -8]) == -5.0




def test_r1_par_media_de_inteiros_nao_inteira():
    # Média de 1 e 2 não é inteira: confirma uso de divisão real
    assert median([1, 2, 3, 4, 5, 6]) == 3.5


def test_r1_par_com_floats():
    assert median([1.0, 2.0, 3.0, 4.0]) == 2.5


# ---------------------------------------------------------------------------
# R1 — Valores-limite do índice (len // 2 - 1 e len // 2) nos dois ramos
# ---------------------------------------------------------------------------

def test_r1_limite_par_centrais_nas_extremidades_do_meio():
    # Verifica que l[len//2 - 1] e l[len//2] são os dois elementos usados
    assert median([10, 20, 30, 40, 50, 60]) == 35.0


def test_r1_limite_impar_primeiro_indice_do_meio():
    # Lista de 5: índice do meio é 2
    assert median([10, 20, 30, 40, 50]) == 30


def test_r1_limite_impar_ultimo_elemento_nao_e_mediana():
    assert median([1, 2, 100]) == 2


def test_r1_limite_impar_primeiro_elemento_nao_e_mediana():
    assert median([-100, 2, 3]) == 2


# ---------------------------------------------------------------------------
# R1 — Efeito colateral: a lista de entrada não deve ser alterada
# (sorted cria nova lista; comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_nao_altera_lista_original():
    entrada = [3, 1, 2, 4, 5]
    median(entrada)
    assert entrada == [3, 1, 2, 4, 5]


def test_r1_nao_altera_lista_original_par():
    entrada = [-10, 4, 6, 1000, 10, 20]
    median(entrada)
    assert entrada == [-10, 4, 6, 1000, 10, 20]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / casos de erro (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_index_error():
    # len == 0 -> ramo par -> acesso a l[-1] em lista vazia
    with pytest.raises(IndexError):
        median([])


def test_r1_tipos_nao_comparaveis_levanta_type_error():
    # sorted() não consegue comparar str com int
    with pytest.raises(TypeError):
        median([1, "2", 3])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        median([1, None, 3])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        median(5)
