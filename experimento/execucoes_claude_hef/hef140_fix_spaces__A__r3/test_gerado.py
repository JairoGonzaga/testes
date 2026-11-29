import pytest
from alvo import fix_spaces


# R1 — Substituição de espaços por underscores e de sequências de mais de 2 espaços por "-"

def test_r1_sem_espacos_permanece_igual():
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_unico_vira_underscore():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_inicial_unico_vira_underscore():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_viram_hifen():
    assert fix_spaces(" Example   3") == "_Example-3"


def test_r1_dois_espacos_consecutivos_viram_dois_underscores():
    # Limite: "mais de 2 consecutivos" é a condição para usar "-";
    # com exatamente 2 espaços, a regra de substituição por underscore se aplica.
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_consecutivos_no_limite_viram_hifen():
    # Limite: 3 espaços consecutivos é o primeiro caso de "mais de 2".
    assert fix_spaces("a   b") == "a-b"


def test_r1_string_vazia_retorna_vazia():
    assert fix_spaces("") == ""


def test_r1_somente_um_espaco():
    assert fix_spaces(" ") == "_"


def test_r1_somente_dois_espacos():
    assert fix_spaces("  ") == "__"


def test_r1_somente_tres_espacos_viram_hifen():
    assert fix_spaces("   ") == "-"


def test_r1_sequencia_longa_de_espacos_vira_um_hifen():
    assert fix_spaces("a         b") == "a-b"


def test_r1_multiplas_sequencias_independentes():
    # Um grupo com 2 espaços (underscores) e outro com 4 (hífen) no mesmo texto.
    assert fix_spaces("a  b    c") == "a__b-c"


def test_r1_espacos_no_final_do_texto():
    assert fix_spaces("Example ") == "Example_"
    assert fix_spaces("Example   ") == "Example-"


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("Example", "Example"),
        ("Example 1", "Example_1"),
        (" Example 2", "_Example_2"),
        (" Example   3", "_Example-3"),
    ],
)
def test_r1_exemplos_da_docstring(entrada, esperado):
    assert fix_spaces(entrada) == esperado
