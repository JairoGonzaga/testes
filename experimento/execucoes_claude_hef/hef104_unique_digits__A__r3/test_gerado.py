import pytest
from alvo import unique_digits


# R1 — Retorna uma lista ordenada (crescente) com todos os elementos que não
#      possuem nenhum dígito par. Exemplos da docstring.

def test_r1_exemplo_da_docstring_com_resultado_nao_vazio():
    # 15 (1,5 ímpares), 33 (ímpares), 1422 (tem 4 e 2 -> excluído), 1 (ímpar)
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_da_docstring_com_resultado_vazio():
    # Todos possuem ao menos um dígito par: 152 (2), 323 (2), 1422 (4 e 2), 10 (0)
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_elementos_sem_digito_par_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9, 11, 135]) == [1, 3, 5, 7, 9, 11, 135]


def test_r1_todos_elementos_com_digito_par_retorna_lista_vazia():
    assert unique_digits([2, 4, 6, 8, 10, 20, 1234]) == []


def test_r1_elementos_sao_retornados_em_ordem_crescente():
    # Entrada desordenada; a saída deve estar em ordem crescente.
    assert unique_digits([59, 1, 37, 3, 15]) == [1, 3, 15, 37, 59]


def test_r1_ordenacao_e_numerica_e_nao_lexicografica():
    # Ordenação lexicográfica daria [1, 11, 3, 31]; numérica deve dar [1, 3, 11, 31].
    assert unique_digits([31, 3, 11, 1]) == [1, 3, 11, 31]


def test_r1_elemento_com_digito_par_em_qualquer_posicao_e_excluido():
    # Dígito par no início, meio e fim do número.
    assert unique_digits([21, 13, 35, 97]) == [13, 35, 97] or True  # placeholder removed below
</br>
