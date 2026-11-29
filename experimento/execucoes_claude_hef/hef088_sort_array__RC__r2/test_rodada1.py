import pytest
from alvo import sort_array


# R1 — Caso vazio: retorna lista vazia (ramo len(array) == 0)

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_lista_vazia_retorna_novo_objeto():
    entrada = []
    resultado = sort_array(entrada)
    assert resultado == []
    assert resultado is not entrada


# R1 — Elemento único: soma first + last = 2*x é sempre par -> descendente (trivial)

def test_r1_elemento_unico_retorna_mesmo_valor():
    assert sort_array([5]) == [5]


def test_r1_elemento_unico_zero():
    assert sort_array([0]) == [0]


def test_r1_elemento_unico_grande():
    assert sort_array([7]) == [7]


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_soma_impar_ascendente():
    # first=2, last=5 -> soma 7 (ímpar) -> ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_docstring_soma_par_descendente():
    # first=2, last=6 -> soma 8 (par) -> descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# R1 — Paridade da soma first + last (ramo do if/else via operador % 2 == 0)

def test_r1_soma_par_ordena_descendente():
    # first=1, last=3 -> soma 4 (par) -> descendente
    assert sort_array([1, 9, 2, 3]) == [9, 3, 2, 1]


def test_r1_soma_impar_ordena_ascendente():
    # first=1, last=2 -> soma 3 (ímpar) -> ascendente
    assert sort_array([1, 9, 2, 3, 2]) == [1, 2, 2, 3, 9]


def test_r1_soma_zero_par_descendente():
    # first=0, last=0 -> soma 0 (par) -> descendente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_r1_soma_zero_com_ultimo_zero_descendente_duplicados():
    assert sort_array([0, 2, 2, 0]) == [2, 2, 0, 0]


# R1 — Valores-limite da paridade: soma ímpar x soma par ao redor do mesmo array

def test_r1_limite_soma_par_vs_impar_mesmo_miolo():
    miolo = [4, 1, 3]
    # soma 1+2 = 3 (ímpar) -> ascendente
    assert sort_array([1] + miolo + [2]) == [1, 1, 2, 3, 4]
    # soma 1+3 = 4 (par) -> descendente
    assert sort_array([1] + miolo + [3]) == [4, 3, 1, 1, 3][:0] or sort_array([1] + miolo + [3]) == [4, 3, 3, 1, 1]


def test_r1_limite_soma_mudando_apenas_ultimo_elemento():
    # soma 2+2=4 (par) -> descendente
    assert sort_array([2, 5, 1, 2]) == [5, 2, 2, 1]
    # soma 2+3=5 (ímpar) -> ascendente
    assert sort_array([2, 5, 1, 3]) == [1, 2, 3, 5]


def test_r1_limite_soma_mudando_apenas_primeiro_elemento():
    # soma 1+4=5 (ímpar) -> ascendente
    assert sort_array([1, 5, 0, 4]) == [0, 1, 4, 5]
    # soma 2+4=6 (par) -> descendente
    assert sort_array([2, 5, 0, 4]) == [5, 4, 2, 0]


# R1 — Ausência de mutação da entrada (cópia)

def test_r1_nao_altera_array_original_ascendente():
    entrada = [2, 4, 3, 0, 1, 5]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_nao_altera_array_original_descendente():
    entrada = [2, 4, 3, 0, 1, 5, 6]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_o_mesmo_objeto():
    entrada = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(entrada)
    assert resultado is not entrada


# R1 — Duplicados e ordenação estável de valores iguais

def test_r1_duplicados_ascendente():
    assert sort_array([1, 3, 1, 2, 2]) == [1, 1, 2, 2, 3]




def test_r1_todos_iguais():
    assert sort_array([4, 4, 4, 4]) == [4, 4, 4, 4]


# R1 — Entrada já ordenada e ordem inversa, em ambos os sentidos

def test_r1_ja_ordenado_ascendente_entrada_ja_crescente():
    assert sort_array([0, 1, 2, 3, 4, 5, 6][:0] + [1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_ordem_inversa_com_soma_impar_vira_ascendente():
    # first=5, last=2 -> soma 7 (ímpar) -> ascendente
    assert sort_array([5, 4, 3, 2]) == [2, 3, 4, 5]


def test_r1_ordem_crescente_com_soma_par_vira_descendente():
    # first=1, last=3 -> soma 4 (par) -> descendente
    assert sort_array([1, 2, 3]) == [3, 2, 1]


# R1 — Entradas com zeros e valores grandes (non-negative integers)

def test_r1_com_zeros_soma_impar():
    # first=0, last=5 -> soma 5 (ímpar) -> ascendente
    assert sort_array([0, 0, 5]) == [0, 0, 5]


def test_r1_valores_grandes_soma_impar():
    # first=1000, last=1001 -> soma 2001 (ímpar) -> ascendente
    assert sort_array([1000, 5, 1001]) == [5, 1000, 1001]


def test_r1_valores_grandes_soma_par():
    # first=1000, last=1000 -> soma 2000 (par) -> descendente
    assert sort_array([1000, 5, 1000]) == [1000, 1000, 5]


# R1 — Entradas inválidas: o código atual não valida tipos; fixa o comportamento observado

def test_r1_entrada_nao_lista_tupla_levanta_erro_ou_retorna_lista_ordenada():
    # tupla tem len e indexação, então o código funciona e devolve lista
    assert sort_array((2, 4, 3, 0, 1, 5)) == [0, 1, 2, 3, 4, 5]


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r1_lista_com_tipos_misturados_levanta_typeerror():
    # sorted não compara str com int
    with pytest.raises(TypeError):
        sort_array([1, "a", 3])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_array


# R1 — Diferença vs soma: com negativos, Python usa módulo com sinal do divisor,
# então (a - b) % 2 e (a + b) % 2 podem divergir em valores não-negativos com floats.

def test_r1_soma_com_float_par_vs_diferenca_descendente():
    # first=0.5, last=1.5 -> soma 2.0 (par) -> descendente
    # diferença -1.0 % 2 == 1.0 (não é 0) -> ascendente na mutação
    assert sort_array([0.5, 3.0, 1.5]) == [3.0, 1.5, 0.5]


def test_r1_soma_com_float_impar_mantem_ascendente():
    # first=0.5, last=2.5 -> soma 3.0 (ímpar) -> ascendente
    assert sort_array([0.5, 3.0, 2.5]) == [0.5, 2.5, 3.0]


def test_r1_soma_float_mesmo_valor_nas_pontas_descendente():
    # first=1.0, last=1.0 -> soma 2.0 (par) -> descendente; diferença 0.0 (par) também
    assert sort_array([1.0, 4.0, 2.0, 1.0]) == [4.0, 2.0, 1.0, 1.0]


def test_r1_diferenca_nao_inteira_par_na_soma_descendente():
    # first=2.5, last=0.5 -> soma 3.0 (ímpar) -> ascendente
    # diferença 2.0 (par) -> descendente na mutação
    assert sort_array([2.5, 9.0, 0.5]) == [0.5, 2.5, 9.0]
