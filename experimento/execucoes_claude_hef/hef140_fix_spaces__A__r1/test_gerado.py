import pytest
from alvo import fix_spaces


# R1 — Substituição de espaços por underscores, e de sequências de mais de 2
# espaços consecutivos por "-" (conforme os exemplos da docstring).


def test_r1_string_sem_espacos_permanece_igual():
    assert fix_spaces("Example") == "Example"


def test_r1_um_espaco_vira_underscore():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_inicial_vira_underscore():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_viram_hifen():
    assert fix_spaces(" Example   3") == "_Example-3"


def test_r1_dois_espacos_consecutivos_viram_dois_underscores():
    # Fronteira: "mais de 2" consecutivos é o limite para usar "-";
    # exatamente 2 espaços consecutivos não ativam a regra do hífen.
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_consecutivos_viram_hifen_no_limite():
    # Fronteira: 3 espaços consecutivos é o primeiro caso de "mais de 2".
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_consecutivos_viram_hifen():
    assert fix_spaces("a    b") == "a-b"


def test_r1_espacos_isolados_e_sequencia_longa_no_mesmo_texto():
    assert fix_spaces("a b    c") == "a_b-c"


def test_r1_string_vazia_permanece_vazia():
    # Valor-limite: string vazia não contém espaços.
    assert fix_spaces("") == ""


def test_r1_apenas_espacos_consecutivos_viram_hifen():
    # Sequência de 3+ espaços sem outros caracteres.
    assert fix_spaces("   ") == "-"


def test_r1_apenas_um_espaco_vira_underscore():
    assert fix_spaces(" ") == "_"


def test_r1_apenas_dois_espacos_viram_dois_underscores():
    assert fix_spaces("  ") == "__"
