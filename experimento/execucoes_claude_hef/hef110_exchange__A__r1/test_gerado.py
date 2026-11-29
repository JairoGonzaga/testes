import pytest
from alvo import exchange


# R1 — Possível trocar elementos para que lst1 contenha apenas pares -> "YES"
# Regra: o número de trocas é ilimitado; a decisão depende apenas de haver
# elementos ímpares em lst1 que possam ser substituídos por pares de lst2.

def test_r1_exemplo_da_docstring_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


# R1 — Não é possível trocar para que lst1 fique só com pares -> "NO"

def test_r1_exemplo_da_docstring_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# R1 — lst1 já contém apenas pares: nenhuma troca é necessária -> "YES"

def test_r1_lst1_ja_so_pares_retorna_yes():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


# R1 — lst1 com um único ímpar e lst2 com pelo menos um par -> "YES"

def test_r1_um_impar_em_lst1_e_par_disponivel_em_lst2_yes():
    assert exchange([1], [2]) == "YES"


# R1 — lst1 com um único ímpar e lst2 sem pares -> "NO"

def test_r1_um_impar_em_lst1_sem_par_em_lst2_no():
    assert exchange([1], [1]) == "NO"


# R1 — Ímpares em lst1 são todos substituíveis pelos pares de lst2 -> "YES"
# (quantidade de pares em lst2 é suficiente, trocas ilimitadas)

def test_r1_varios_impares_com_pares_suficientes_em_lst2_yes():
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


# R1 — Quantidade de pares em lst2 menor que a de ímpares em lst1 ainda deve ser "YES"
# pois não há limite de trocas e um mesmo par pode ser reutilizado conforme a
# especificação permite trocar elementos sem restrição de quantidade.

def test_r1_menos_pares_que_impares_ainda_yes_sem_limite_de_trocas():
    assert exchange([1, 3, 5, 7], [2]) == "YES"


# R1 — Ímpares em lst1 sem nenhum par disponível em lst2 -> "NO"

def test_r1_varios_impares_sem_pares_em_lst2_no():
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


# R1 — Apenas um dos ímpares de lst1 sem par disponível torna a resposta "NO"
# (lst2 com ímpares e nenhum par)

def test_r1_mistura_pares_e_impares_em_lst1_sem_pares_em_lst2_no():
    assert exchange([2, 4, 1], [3, 5]) == "NO"


# R1 — Pares em lst1 mantidos, ímpar substituído por par de lst2 -> "YES"

def test_r1_mistura_pares_e_impares_em_lst1_com_par_em_lst2_yes():
    assert exchange([2, 4, 1], [6]) == "YES"


# R1 — Valores-limite: zero é par, deve ser considerado válido em lst1 -> "YES"

def test_r1_zero_em_lst1_e_par_yes():
    assert exchange([0, 2], [1]) == "YES"


# R1 — Valores-limite: zero em lst2 é um par disponível para troca -> "YES"

def test_r1_zero_em_lst2_como_par_disponivel_yes():
    assert exchange([1], [0]) == "YES"


# R1 — Valores negativos pares e ímpares são classificados pela paridade -> "YES"

def test_r1_negativos_pares_disponiveis_yes():
    assert exchange([-1], [-2]) == "YES"


# R1 — Valores negativos ímpares sem pares disponíveis -> "NO"

def test_r1_negativos_impares_sem_pares_no():
    assert exchange([-1, -3], [-5, -7]) == "NO"


# R1 — Listas de tamanhos diferentes: a decisão depende só da paridade -> "YES"

def test_r1_listas_de_tamanhos_diferentes_yes():
    assert exchange([1, 3], [2, 4, 6, 8]) == "YES"


# R1 — Listas de tamanhos diferentes com lst2 sem pares -> "NO"

def test_r1_listas_de_tamanhos_diferentes_no():
    assert exchange([1, 3, 5, 7, 9], [1]) == "NO"


# R1 — Números grandes: paridade é preservada -> "YES"

def test_r1_numeros_grandes_yes():
    assert exchange([10**12 + 1], [10**12]) == "YES"


# R1 — Números grandes ímpares sem pares em lst2 -> "NO"

def test_r1_numeros_grandes_no():
    assert exchange([10**12 + 1], [10**12 + 3]) == "NO"
