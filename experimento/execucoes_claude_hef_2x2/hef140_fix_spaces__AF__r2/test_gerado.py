import pytest
from alvo import fix_spaces


# R1 — Substituição de espaços por underscores e de sequências de mais de
# 2 espaços consecutivos por "-"


def test_r1_string_sem_espacos_permanece_igual():
    # Exemplo da docstring
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_unico_no_meio_vira_underscore():
    # Exemplo da docstring
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_unico_no_inicio_vira_underscore():
    # Exemplo da docstring
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_viram_hifen():
    # Exemplo da docstring: mais de 2 espaços consecutivos -> "-"
    assert fix_spaces(" Example   3") == "_Example-3"


def test_r1_dois_espacos_consecutivos_viram_dois_underscores():
    # Fronteira: exatamente 2 espaços consecutivos NÃO é "mais de 2",
    # portanto cada espaço é substituído por "_"
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_consecutivos_viram_hifen_fronteira():
    # Fronteira: exatamente 3 espaços consecutivos é "mais de 2" -> "-"
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_consecutivos_viram_um_hifen():
    # Todos os espaços consecutivos (mais de 2) são substituídos por um único "-"
    assert fix_spaces("a    b") == "a-b"


def test_r1_multiplas_sequencias_independentes():
    # Sequência de 1 espaço -> "_"; sequência de 3 -> "-"; sequência de 2 -> "__"
    assert fix_spaces("a b   c  d") == "a_b-c__d"


def test_r1_espacos_no_fim_da_string():
    # Espaços no fim seguem a mesma regra
    assert fix_spaces("abc ") == "abc_"
    assert fix_spaces("abc   ") == "abc-"


def test_r1_string_vazia_retorna_vazia():
    # Fronteira: string vazia não contém espaços
    assert fix_spaces("") == ""


def test_r1_apenas_espacos_com_mais_de_dois_vira_hifen():
    # Entrada composta somente por espaços consecutivos (mais de 2)
    assert fix_spaces("   ") == "-"


def test_r1_apenas_um_espaco_vira_underscore():
    # Fronteira: um único espaço
    assert fix_spaces(" ") == "_"
