import pytest
from alvo import exchange


# R1 — Retorna "YES" se for possível trocar elementos entre lst1 e lst2
# de forma que todos os elementos de lst1 sejam pares; caso contrário "NO".
# Sem limite de elementos trocados. Listas não vazias.


def test_r1_exemplo_docstring_yes():
    # Exemplo da especificação: lst2 contém pares suficientes para substituir os ímpares
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_exemplo_docstring_no():
    # Exemplo da especificação: lst2 não contém pares suficientes
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_r1_lst1_ja_toda_par_retorna_yes():
    # Nenhuma troca necessária: lst1 já contém apenas pares
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_toda_par_com_lst2_impar_retorna_yes():
    # lst1 já só com pares, mesmo com lst2 composta de ímpares
    assert exchange([2], [7]) == "YES"


def test_r1_um_impar_em_lst1_e_um_par_em_lst2_retorna_yes():
    # Uma troca basta: o ímpar de lst1 é trocado pelo par de lst2
    assert exchange([1], [2]) == "YES"


def test_r1_um_impar_em_lst1_e_so_impares_em_lst2_retorna_no():
    # Não há par disponível em lst2 para substituir o ímpar de lst1
    assert exchange([1], [3]) == "NO"


def test_r1_quantidade_de_pares_suficiente_retorna_yes():
    # Há exatamente tantos pares em lst2 quantos ímpares em lst1
    assert exchange([1, 3], [2, 4]) == "YES"


def test_r1_quantidade_de_pares_insuficiente_retorna_no():
    # Há menos pares em lst2 do que ímpares em lst1
    assert exchange([1, 3, 5], [2, 4]) == "NO"


def test_r1_troca_nao_limitada_quantidade_de_elementos():
    # Sem limite de trocas: vários ímpares podem ser trocados
    assert exchange([1, 3, 5, 7], [2, 4, 6, 8]) == "YES"


def test_r1_pares_em_lst1_nao_dependem_de_lst2():
    # Elementos pares já presentes em lst1 não exigem troca
    assert exchange([2, 1], [4]) == "YES"


def test_r1_resultado_e_string_yes_ou_no():
    # O retorno deve ser exatamente uma das strings especificadas
    assert exchange([1], [2]) in ("YES", "NO")
    assert exchange([1], [3]) in ("YES", "NO")


def test_r1_lista_unitaria_par_sem_troca():
    # Valor-limite: listas de um único elemento
    assert exchange([4], [1]) == "YES"


def test_r1_lista_unitaria_impar_sem_par_disponivel():
    # Valor-limite: lst1 com um único ímpar e lst2 sem pares
    assert exchange([9], [1]) == "NO"
