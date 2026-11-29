import pytest
from alvo import exchange


# R1 — Retorna "YES" quando é possível trocar elementos para que todos os
# elementos de lst1 sejam pares; caso contrário, retorna "NO".

def test_r1_exemplo_docstring_yes():
    # Exemplo da docstring: lst1 já é toda par, logo a troca é possível.
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_exemplo_docstring_no():
    # Exemplo da docstring: lst2 não tem pares suficientes para substituir
    # os ímpares de lst1.
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


def test_r1_lst1_ja_toda_par_retorna_yes():
    # Se lst1 já contém apenas pares, não há nada a trocar.
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_toda_impar_lst2_sem_pares_retorna_no():
    # Nenhum elemento de lst2 é par, portanto não há como substituir os ímpares.
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


def test_r1_lst1_toda_impar_lst2_com_pares_suficientes_retorna_yes():
    # lst2 tem pares suficientes para substituir todos os ímpares de lst1.
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_r1_pares_insuficientes_em_lst2_retorna_no():
    # lst1 tem 3 ímpares, mas lst2 possui apenas 2 pares.
    assert exchange([1, 3, 5], [2, 4, 7]) == "NO"


def test_r1_pares_exatamente_suficientes_em_lst2_retorna_yes():
    # Fronteira: a quantidade de pares em lst2 é exatamente igual à
    # quantidade de ímpares em lst1.
    assert exchange([1, 3], [2, 4]) == "YES"


def test_r1_um_impar_e_um_par_disponivel_retorna_yes():
    # Caso mínimo com um único ímpar em lst1 e um par em lst2.
    assert exchange([1], [2]) == "YES"


def test_r1_um_impar_sem_par_disponivel_retorna_no():
    # Caso mínimo: não há par em lst2 para substituir o ímpar de lst1.
    assert exchange([1], [3]) == "NO"


def test_r1_listas_de_um_elemento_par_retorna_yes():
    # Fronteira mínima com elemento par em lst1.
    assert exchange([2], [1]) == "YES"


def test_r1_nao_ha_limite_de_trocas_retorna_yes():
    # Não há limite no número de trocas: um único par em lst2 não é suficiente
    # para dois ímpares em lst1 apenas se fosse usado uma vez; a regra
    # permite trocas repetidas, então com lst2 contendo pares suficientes
    # a resposta é YES independentemente da ordem.
    assert exchange([1, 3, 2, 4], [6, 8]) == "YES"


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    # A possibilidade de troca não depende da posição dos elementos.
    assert exchange([3, 1], [2, 4]) == "YES"
    assert exchange([1, 3], [4, 2]) == "YES"


def test_r1_lst2_com_mais_pares_que_necessario_retorna_yes():
    # Excesso de pares em lst2 não impede a troca.
    assert exchange([1], [2, 4, 6, 8]) == "YES"


def test_r1_lst1_com_zero_contido_como_par_retorna_yes():
    # Zero é par; lst1 contendo apenas zero e pares deve resultar em YES.
    assert exchange([0, 2], [1, 3]) == "YES"


def test_r1_numeros_negativos_pares_e_impares():
    # Números negativos são tratados pela mesma paridade.
    assert exchange([-1, -3], [-2, -4]) == "YES"
    assert exchange([-1, -3], [-5, -7]) == "NO"


def test_r1_retorno_e_string_exata():
    # O retorno deve ser exatamente a string "YES" ou "NO".
    assert exchange([2], [2]) == "YES"
    assert exchange([1], [1]) == "NO"
