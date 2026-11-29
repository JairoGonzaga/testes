import pytest
from alvo import next_smallest


# R1 — Retorna o 2º menor elemento distinto da lista; None se não existir.

# Exemplos da docstring
def test_r1_exemplo_docstring_ordenada():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_docstring_desordenada():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_docstring_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# Caminho: len(lst) < 2 -> None (lado verdadeiro da condição)
def test_r1_lista_com_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r1_lista_com_um_elemento_negativo_retorna_none():
    assert next_smallest([-3]) is None


def test_r1_lista_com_zero_retorna_none():
    assert next_smallest([0]) is None


# Caminho: len(lst) == 2 (limite inferior do lado falso)
def test_r1_dois_elementos_distintos_retorna_o_maior():
    assert next_smallest([1, 2]) == 2


def test_r1_dois_elementos_distintos_ordem_invertida():
    assert next_smallest([2, 1]) == 2


def test_r1_dois_elementos_distintos_negativos():
    assert next_smallest([-5, -1]) == -1


# Deduplicação via set: repetições não contam como elementos distintos
def test_r1_duplicatas_nao_contam_como_segundo_elemento():
    assert next_smallest([1, 1, 2]) == 2


def test_r1_todos_duplicados_com_mais_de_dois_elementos_retorna_none():
    assert next_smallest([3, 3, 3, 3]) is None


def test_r1_duplicatas_intercaladas():
    assert next_smallest([4, 2, 4, 2, 9, 9]) == 4


def test_r1_muitas_repeticoes_do_menor_valor():
    assert next_smallest([1, 1, 1, 1, 1, 5]) == 5


# Ordenação: o resultado é o 2º menor, não o 2º da posição
def test_r1_retorna_segundo_menor_nao_segunda_posicao():
    assert next_smallest([10, 20, 5]) == 10


def test_r1_maximo_no_inicio():
    assert next_smallest([99, 3, 1, 2]) == 2


def test_r1_lista_decrescente():
    assert next_smallest([5, 4, 3, 2, 1]) == 2


# Valores negativos, zero e misturados
def test_r1_inclui_zero_e_negativos():
    assert next_smallest([0, -1, 3]) == 0


def test_r1_apenas_negativos():
    assert next_smallest([-10, -20, -30]) == -20


def test_r1_valores_grandes():
    assert next_smallest([10**12, 10**6, 10**9]) == 10**9


# Tipos de entrada: aceita qualquer iterável de elementos comparáveis
def test_r1_aceita_tupla_como_entrada():
    assert next_smallest((9, 4, 7)) == 7


def test_r1_aceita_tupla_vazia_retorna_none():
    assert next_smallest(()) is None


def test_r1_aceita_range_como_entrada():
    assert next_smallest(range(5)) == 1


def test_r1_aceita_set_como_entrada():
    assert next_smallest({3, 1, 2}) == 2


# Entradas inválidas: o código não as trata explicitamente
def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r1_inteiro_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r1_elementos_nao_comparaveis_levantam_type_error():
    with pytest.raises(TypeError):
        next_smallest([1, "a", 2])


# Comportamento com floats e mistura numérica
def test_r1_floats_distintos():
    assert next_smallest([2.5, 1.5, 3.0]) == 2.5


def test_r1_int_e_float_iguais_sao_deduplicados():
    # 1 == 1.0 e hash(1) == hash(1.0): o set colapsa os dois
    assert next_smallest([1, 1.0, 2]) == 2


# Não modifica a lista original
def test_r1_nao_altera_lista_de_entrada():
    entrada = [5, 1, 4, 3, 2]
    next_smallest(entrada)
    assert entrada == [5, 1, 4, 3, 2]


# Determinismo: mesma entrada, mesma saída
def test_r1_chamadas_repetidas_retornam_mesmo_resultado():
    entrada = [8, 3, 3, 6]
    assert next_smallest(entrada) == next_smallest(entrada) == 6
