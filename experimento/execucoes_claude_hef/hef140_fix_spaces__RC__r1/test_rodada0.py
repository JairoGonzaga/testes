import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos_mantem_string():
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_simples_vira_underscore():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_inicial_simples():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_viram_hifen():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 - Valores-limite da contagem de espacos consecutivos (0, 1, 2, 3)
# ---------------------------------------------------------------------------

def test_r1_zero_espacos_no_meio():
    assert fix_spaces("ab") == "ab"


def test_r1_um_espaco_no_meio():
    assert fix_spaces("a b") == "a_b"


def test_r1_dois_espacos_no_meio_viram_dois_underscores():
    # limite: end - start == 2 -> nao e > 2, usa ramo "_" * n
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_no_meio_viram_hifen():
    # limite: end - start == 3 -> > 2, usa ramo "-"
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_no_meio_viram_hifen():
    assert fix_spaces("a    b") == "a-b"


# ---------------------------------------------------------------------------
# R1 - Sequencias no inicio, meio e fim (ramos do laco e pos-laco)
# ---------------------------------------------------------------------------

def test_r1_um_espaco_no_inicio():
    assert fix_spaces(" a") == "_a"


def test_r1_dois_espacos_no_inicio():
    assert fix_spaces("  a") == "__a"


def test_r1_tres_espacos_no_inicio():
    assert fix_spaces("   a") == "-a"


def test_r1_um_espaco_no_fim_pos_laco():
    # ramo pos-laco: end - start == 1 -> "_"
    assert fix_spaces("a ") == "a_"


def test_r1_dois_espacos_no_fim_pos_laco():
    # ramo pos-laco: end - start == 2 -> "_" (nao "__")
    assert fix_spaces("a  ") == "a_"


def test_r1_tres_espacos_no_fim_pos_laco():
    # ramo pos-laco: end - start == 3 -> "-"
    assert fix_spaces("a   ") == "a-"


def test_r1_quatro_espacos_no_fim_pos_laco():
    assert fix_spaces("a    ") == "a-"


def test_r1_espacos_apenas_com_um_espaco():
    # somente espaco: laco nunca emite caractere; pos-laco com end-start == 1
    assert fix_spaces(" ") == "_"


def test_r1_espacos_apenas_com_dois_espacos():
    assert fix_spaces("  ") == "_"


def test_r1_espacos_apenas_com_tres_espacos():
    assert fix_spaces("   ") == "-"


def test_r1_espacos_apenas_com_muitos_espacos():
    assert fix_spaces("      ") == "-"


# ---------------------------------------------------------------------------
# R1 - Entradas vazias e caracteres nao-espaco
# ---------------------------------------------------------------------------

def test_r1_string_vazia():
    assert fix_spaces("") == ""


def test_r1_um_caractere_sem_espaco():
    assert fix_spaces("x") == "x"


def test_r1_um_caractere_com_espaco_depois():
    assert fix_spaces("x ") == "x_"


def test_r1_caractere_com_espaco_antes():
    assert fix_spaces(" x") == "_x"


# ---------------------------------------------------------------------------
# R1 - Combinacoes de sequencias de tamanhos distintos
# ---------------------------------------------------------------------------

def test_r1_multiplas_sequencias_mistas():
    # 1 espaco -> "_", 2 -> "__", 3 -> "-", 4 -> "-"
    assert fix_spaces("a b  c   d    e") == "a_b__c-d-e"


def test_r1_sequencias_consecutivas_de_palavras():
    assert fix_spaces("one two  three   four") == "one_two__three-four"


def test_r1_espacos_no_inicio_meio_e_fim():
    assert fix_spaces("  a   b  ") == "__a-b_"


def test_r1_inicio_com_tres_e_fim_com_um():
    assert fix_spaces("   a b ") == "-a_b_"


# ---------------------------------------------------------------------------
# R1 - Caracteres que nao sao espaco preservados (inclui tabs/newlines)
# ---------------------------------------------------------------------------

def test_r1_tab_nao_e_substituido():
    assert fix_spaces("a\tb") == "a\tb"


def test_r1_newline_nao_e_substituido():
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_tab_seguido_de_espaco():
    assert fix_spaces("a\t b") == "a\t_b"


def test_r1_caracteres_unicode_preservados():
    assert fix_spaces("café com leite") == "café_com_leite"


def test_r1_caracteres_especiais_preservados():
    assert fix_spaces("a-b_c.d") == "a-b_c.d"


def test_r1_hifen_existente_nao_muda_com_espaco():
    assert fix_spaces("a- b") == "a-_b"


# ---------------------------------------------------------------------------
# R1 - Entradas com numeros
# ---------------------------------------------------------------------------

def test_r1_numeros_com_espacos_simples():
    assert fix_spaces("1 2 3") == "1_2_3"


def test_r1_numeros_com_espacos_longos():
    assert fix_spaces("1   2") == "1-2"
