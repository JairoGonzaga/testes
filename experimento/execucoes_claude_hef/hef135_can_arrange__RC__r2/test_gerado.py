import pytest

from alvo import can_arrange


# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; senão -1.


def test_r1_exemplo_docstring_retorna_3():
    # Exemplo da docstring: 4 > 3 na posição 3 é a última quebra de ordem
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_quebra_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


def test_r1_lista_vazia_retorna_menos_1():
    # Laço não executa (i=1 não < 0); retorna valor inicial -1
    assert can_arrange([]) == -1


def test_r1_um_elemento_retorna_menos_1():
    # len=1: i=1 não < 1; laço não executa
    assert can_arrange([7]) == -1


def test_r1_dois_elementos_crescentes_retorna_menos_1():
    # Fronteira mínima do laço: i=1 entra, arr[1] < arr[0] é falso
    assert can_arrange([1, 2]) == -1


def test_r1_dois_elementos_decrescentes_retorna_1():
    # Primeira iteração já satisfaz arr[i] < arr[i-1]; índice 1 é o maior
    assert can_arrange([2, 1]) == 1


def test_r1_quebra_apenas_no_inicio_retorna_1():
    # Única quebra na posição 1
    assert can_arrange([3, 1, 2, 4]) == 1


def test_r1_quebra_apenas_no_final_retorna_ultimo_indice():
    # Única quebra na última posição (len-1)
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_multiplas_quebras_retorna_maior_indice():
    # Quebras em 1, 3 e 5; o código sobrescreve ind e fica com o último
    assert can_arrange([5, 1, 6, 2, 7, 3]) == 5


def test_r1_quebra_no_meio_retorna_indice_da_quebra():
    assert can_arrange([1, 2, 3, 2, 4, 5]) == 3


def test_r1_negativos_com_quebra_retorna_indice_correto():
    assert can_arrange([-5, -3, -4, -1]) == 2


def test_r1_negativos_sem_quebra_retorna_menos_1():
    assert can_arrange([-10, -5, -2, 0]) == -1


def test_r1_decrescente_estrito_retorna_ultimo_indice():
    # Toda posição i>=1 é quebra; o maior é len-1
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_r1_quebra_com_valor_igual_ao_anterior_nao_conta_como_quebra():
    # Operador estrito '<': arr[i] == arr[i-1] não gera quebra
    # (a especificação diz "não contém duplicatas", mas o código fixa este caso)
    assert can_arrange([1, 2, 2, 3]) == -1


def test_r1_quebra_logo_apos_duplicata_igual_retorna_indice_da_quebra():
    # Igualdade em (1,2) não conta; a quebra real é em i=3 (2 < 3? não) -> ver índice 3
    assert can_arrange([1, 1, 3, 2]) == 3


def test_r1_zeros_e_negativos_sem_quebra():
    assert can_arrange([0, 0, 0]) == -1


def test_r1_lista_de_floats_com_quebra():
    assert can_arrange([1.0, 2.5, 2.0, 3.5]) == 2


def test_r1_lista_de_floats_sem_quebra():
    assert can_arrange([0.1, 0.2, 0.3]) == -1


def test_r1_nao_modifica_a_lista_de_entrada():
    # Função apenas lê o array; fixa o comportamento de não-mutação
    entrada = [1, 2, 4, 3, 5]
    copia = list(entrada)
    can_arrange(entrada)
    assert entrada == copia


def test_r1_aceita_tupla_como_sequencia():
    # Código usa len() e indexação; funciona com qualquer sequência
    assert can_arrange((1, 2, 4, 3, 5)) == 3


def test_r1_entrada_none_levanta_type_error():
    # Entrada inválida: len(None) não é suportado
    with pytest.raises(TypeError):
        can_arrange(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(5)


def test_r1_elementos_incomparaveis_levantam_type_error():
    # Comparação entre str e int falha ao avaliar arr[i] < arr[i-1]
    with pytest.raises(TypeError):
        can_arrange([1, "a", 2])
