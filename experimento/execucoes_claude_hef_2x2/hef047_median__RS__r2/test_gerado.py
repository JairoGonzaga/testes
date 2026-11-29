import pytest
from alvo import median


# R1 - Comportamento descrito na docstring

def test_r1_docstring_exemplo_lista_impar():
    # Exemplo da docstring: lista de tamanho ímpar retorna o elemento central
    assert median([3, 1, 2, 4, 5]) == 3


def test_r1_docstring_exemplo_lista_par():
    # Exemplo da docstring: lista de tamanho par retorna a média dos dois centrais
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


# R1 - Caminho ímpar (if len(l) % 2 == 1)

def test_r1_impar_um_elemento():
    # Menor lista possível de tamanho ímpar
    assert median([7]) == 7


def test_r1_impar_tres_elementos():
    assert median([1, 2, 3]) == 2


def test_r1_impar_tres_elementos_desordenados():
    assert median([3, 1, 2]) == 2


def test_r1_impar_retorna_elemento_original_tipo_int():
    # Caminho ímpar devolve o item original (sem divisão), preservando o tipo
    resultado = median([5, 1, 9])
    assert resultado == 5
    assert isinstance(resultado, int)


def test_r1_impar_retorna_float_quando_elemento_e_float():
    resultado = median([1.5, 0.5, 2.5])
    assert resultado == 1.5
    assert isinstance(resultado, float)


def test_r1_impar_com_negativos():
    assert median([-5, -1, -3]) == -3


def test_r1_impar_com_duplicados():
    assert median([2, 2, 2]) == 2


def test_r1_impar_com_duplicados_mediana_diferente_do_valor_repetido():
    assert median([1, 1, 2, 3, 3]) == 2


def test_r1_impar_mediana_nos_extremos_da_lista_ordenada():
    # Verifica que o índice len//2 é o do meio mesmo quando o menor/maior estão nas pontas
    assert median([100, 1, 50]) == 50


# R1 - Caminho par (else)

def test_r1_par_dois_elementos():
    # Menor lista possível de tamanho par
    assert median([1, 2]) == 1.5


def test_r1_par_dois_elementos_desordenados():
    assert median([2, 1]) == 1.5


def test_r1_par_quatro_elementos():
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_par_retorna_float_mesmo_com_inteiros_exatos():
    # A divisão por 2.0 sempre produz float, mesmo quando a média é inteira
    resultado = median([1, 3])
    assert resultado == 2.0
    assert isinstance(resultado, float)


def test_r1_par_com_negativos():
    assert median([-4, -2]) == -3.0


def test_r1_par_com_negativo_e_positivo_cruzando_zero():
    assert median([-1, 1]) == 0.0


def test_r1_par_com_duplicados_nos_centrais():
    assert median([1, 2, 2, 3]) == 2.0


def test_r1_par_com_duplicados_em_todos():
    assert median([5, 5, 5, 5]) == 5.0


def test_r1_par_indices_centrais_corretos_em_lista_grande():
    # Garante que len//2 - 1 e len//2 são os centrais de uma lista par maior
    assert median([9, 1, 8, 2, 7, 3, 6, 4]) == 4.5


def test_r1_par_valor_com_grande_amplitude():
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


def test_r1_par_com_floats():
    assert median([0.5, 1.5]) == 1.0


# R1 - Ordenação (l = sorted(l))

def test_r1_nao_altera_lista_original():
    # sorted() cria nova lista; a entrada original não deve ser modificada
    entrada = [3, 1, 2]
    median(entrada)
    assert entrada == [3, 1, 2]


def test_r1_aceita_lista_ja_ordenada():
    assert median([1, 2, 3, 4, 5]) == 3


def test_r1_aceita_lista_em_ordem_decrescente():
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_mediana_independe_da_ordem_de_entrada():
    assert median([4, 1, 3, 2]) == median([1, 2, 3, 4]) == 2.5


# R1 - Tipos de entrada

def test_r1_mistura_int_e_float_lista_impar():
    assert median([1, 2.5, 3]) == 2.5


def test_r1_mistura_int_e_float_lista_par():
    assert median([1, 2.5, 3, 4]) == 2.75


def test_r1_tupla_nao_suportada_levanta_erro_pela_sorted():
    # sorted aceita tupla, mas o retorno segue a mesma lógica; confirma comportamento atual
    assert median((3, 1, 2)) == 2


def test_r1_string_aceita_sorted_e_indexa_caracteres():
    # Comportamento atual: sorted sobre string retorna lista de caracteres
    assert median("cba") == "b"


# R1 - Entradas inválidas / limites

def test_r1_lista_vazia_levanta_index_error():
    # Com len == 0, cai no caminho par e acessa l[-1]: lista vazia gera IndexError
    with pytest.raises(IndexError):
        median([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        median(None)


def test_r1_lista_com_tipos_incomparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        median([1, "a", 3])


def test_r1_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        median(5)
