import pytest
from alvo import can_arrange


# ---------------------------------------------------------------------------
# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; senão -1.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_retorna_3():
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_descida_retorna_menos1():
    assert can_arrange([1, 2, 3]) == -1


# Caminho: laço não executa (lista vazia) -> retorno -1
def test_r1_lista_vazia_retorna_menos1():
    assert can_arrange([]) == -1


# Caminho: laço não executa (um elemento) -> retorno -1
def test_r1_um_elemento_retorna_menos1():
    assert can_arrange([7]) == -1


# Caminho: dois elementos em ordem crescente -> -1 (limite i=1 sem if verdadeiro)
def test_r1_dois_elementos_crescentes_retorna_menos1():
    assert can_arrange([1, 2]) == -1


# Caminho: dois elementos em ordem decrescente -> índice 1 (limite inferior do if)
def test_r1_dois_elementos_decrescentes_retorna_1():
    assert can_arrange([2, 1]) == 1


# Caminho: descida na primeira posição (i=1) e nenhuma depois
def test_r1_descida_apenas_no_inicio_retorna_1():
    assert can_arrange([3, 1, 2, 4]) == 1


# Caminho: descida apenas no último par -> índice do último elemento
def test_r1_descida_apenas_no_fim_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 0]) == 3


# Caminho: múltiplas descidas -> retorna o MAIOR índice
def test_r1_multiplas_descidas_retorna_maior_indice():
    assert can_arrange([5, 1, 3, 2, 4, 0]) == 5


def test_r1_multiplas_descidas_intercaladas_retorna_ultima():
    assert can_arrange([3, 2, 1]) == 2


# Caminho: descida no meio com subida depois -> índice da descida
def test_r1_descida_no_meio_retorna_indice_da_descida():
    assert can_arrange([1, 3, 2, 4, 5]) == 2


# Valores negativos
def test_r1_valores_negativos_sem_descida_retorna_menos1():
    assert can_arrange([-5, -3, -1, 0]) == -1


def test_r1_valores_negativos_com_descida_retorna_indice():
    assert can_arrange([-1, -3, -2]) == 1


# Limite de comparação: valor igual ao anterior (código usa '<' estrito).
# A especificação diz que não há duplicatas; o código atual, para igualdade,
# NÃO considera descida.
def test_r1_valores_iguais_nao_contam_como_descida_retorna_menos1():
    assert can_arrange([2, 2]) == -1


def test_r1_valores_iguais_seguidos_de_descida_retorna_indice_da_descida():
    assert can_arrange([1, 1, 0]) == 2


# Valores de ponto flutuante
def test_r1_floats_com_descida_retorna_indice():
    assert can_arrange([0.5, 1.5, 1.0, 2.0]) == 2


def test_r1_floats_crescentes_retorna_menos1():
    assert can_arrange([0.1, 0.2, 0.3]) == -1


# Tipos mistos numéricos (comparáveis)
def test_r1_inteiros_e_floats_misturados_com_descida():
    assert can_arrange([1, 2.5, 2.0, 3]) == 2


# Tupla como entrada (sequência indexável)
def test_r1_tupla_com_descida_retorna_indice():
    assert can_arrange((1, 3, 2)) == 2


def test_r1_tupla_crescente_retorna_menos1():
    assert can_arrange((1, 2, 3)) == -1


# Strings (sequências comparáveis caractere a caractere)


def test_r1_string_crescente_retorna_menos1():
    assert can_arrange("abc") == -1


# Entradas inválidas: None não é indexável/len-compatível -> TypeError
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(None)


# Entrada não sequência (inteiro) -> TypeError ao chamar len()
def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(5)


# Lista com tipos incomparáveis -> TypeError na comparação
def test_r1_elementos_incomparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange([1, "a"])


# Lista grande, descida única no meio
def test_r1_lista_grande_com_uma_descida_retorna_indice_correto():
    arr = list(range(1000))
    arr[500], arr[499] = arr[499], arr[500]  # cria descida em i=500
    assert can_arrange(arr) == 500


# Lista grande, crescente -> -1
def test_r1_lista_grande_crescente_retorna_menos1():
    assert can_arrange(list(range(1000))) == -1
