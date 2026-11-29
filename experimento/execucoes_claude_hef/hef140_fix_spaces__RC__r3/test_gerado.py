import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos():
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_simples_no_meio():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_simples_no_inicio():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_no_meio():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 — Entradas degeneradas / vazias
# ---------------------------------------------------------------------------

def test_r1_string_vazia():
    assert fix_spaces("") == ""


def test_r1_apenas_um_espaco():
    assert fix_spaces(" ") == "_"




def test_r1_apenas_tres_espacos():
    assert fix_spaces("   ") == "-"


def test_r1_apenas_quatro_espacos():
    assert fix_spaces("    ") == "-"


# ---------------------------------------------------------------------------
# Valores-limite do critério "end - start > 2" / "end - start > 0"
# (sequência de espaços: 0, 1, 2, 3 no meio da string)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_espacos_no_meio():
    assert fix_spaces("ab") == "ab"


def test_r1_limite_um_espaco_no_meio():
    assert fix_spaces("a b") == "a_b"


def test_r1_limite_dois_espacos_no_meio():
    assert fix_spaces("a  b") == "a__b"


def test_r1_limite_tres_espacos_no_meio():
    assert fix_spaces("a   b") == "a-b"


def test_r1_limite_quatro_espacos_no_meio():
    assert fix_spaces("a    b") == "a-b"


# ---------------------------------------------------------------------------
# Caminhos do laço: espaços no início, meio e fim
# ---------------------------------------------------------------------------

def test_r1_espacos_apenas_no_fim_um():
    assert fix_spaces("abc ") == "abc_"




def test_r1_espacos_apenas_no_fim_tres():
    assert fix_spaces("abc   ") == "abc-"


def test_r1_espacos_apenas_no_fim_quatro():
    assert fix_spaces("abc    ") == "abc-"


def test_r1_espacos_no_inicio_dois():
    assert fix_spaces("  abc") == "__abc"


def test_r1_espacos_no_inicio_tres():
    assert fix_spaces("   abc") == "-abc"


def test_r1_espacos_no_inicio_e_fim_simples():
    assert fix_spaces(" abc ") == "_abc_"


def test_r1_espacos_no_inicio_e_fim_longos():
    assert fix_spaces("   abc   ") == "-abc-"


def test_r1_espacos_no_inicio_e_fim_mistos():
    assert fix_spaces("  abc    ") == "__abc-"


# ---------------------------------------------------------------------------
# Múltiplas sequências no meio da string
# ---------------------------------------------------------------------------

def test_r1_varias_sequencias_mistas():
    assert fix_spaces("a b  c   d    e") == "a_b__c-d-e"


def test_r1_varias_sequencias_apenas_simples():
    assert fix_spaces("a b c d") == "a_b_c_d"


def test_r1_varias_sequencias_apenas_longas():
    assert fix_spaces("a   b   c") == "a-b-c"


# ---------------------------------------------------------------------------
# Caracteres não-espaço e tipos de espaço
# ---------------------------------------------------------------------------

def test_r1_tab_nao_e_tratado_como_espaco():
    assert fix_spaces("a\tb") == "a\tb"


def test_r1_newline_nao_e_tratado_como_espaco():
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_tab_misturado_com_espaco():
    assert fix_spaces("a \tb") == "a_\tb"


def test_r1_caracteres_unicode_preservados():
    assert fix_spaces("café ção") == "café_ção"


def test_r1_digitos_e_pontuacao_preservados():
    assert fix_spaces("a1, b2!") == "a1,_b2!"


def test_r1_underscore_e_hifen_existentes_preservados():
    assert fix_spaces("a_b-c") == "a_b-c"


# ---------------------------------------------------------------------------
# Entradas de tipo inválido (comportamento atual: propaga TypeError)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(123)


