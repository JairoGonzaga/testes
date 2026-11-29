import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos_permanece_igual():
    assert fix_spaces("Example") == "Example"


def test_r1_um_espaco_vira_underscore():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_no_inicio_vira_underscore():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_viram_hifen():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 — Entrada vazia e casos de fronteira de comprimento
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert fix_spaces("") == ""


def test_r1_apenas_um_caractere_sem_espaco():
    assert fix_spaces("a") == "a"


def test_r1_apenas_um_espaco():
    assert fix_spaces(" ") == "_"


def test_r1_apenas_dois_espacos():
    assert fix_spaces("  ") == "__"


def test_r1_apenas_tres_espacos():
    assert fix_spaces("   ") == "-"


def test_r1_apenas_quatro_espacos():
    assert fix_spaces("    ") == "-"


def test_r1_apenas_cinco_espacos():
    assert fix_spaces("     ") == "-"


# ---------------------------------------------------------------------------
# R1 — Fronteira "2 vs 3 espaços" (end - start > 2) no meio da string
# ---------------------------------------------------------------------------

def test_r1_dois_espacos_no_meio_viram_dois_underscores():
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_no_meio_viram_hifen():
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_no_meio_viram_hifen():
    assert fix_spaces("a    b") == "a-b"


def test_r1_um_espaco_no_meio():
    assert fix_spaces("a b") == "a_b"


# ---------------------------------------------------------------------------
# R1 — Fronteira no final da string (ramos finais do código)
# ---------------------------------------------------------------------------

def test_r1_espaco_unico_no_final():
    assert fix_spaces("a ") == "a_"


def test_r1_dois_espacos_no_final():
    assert fix_spaces("a  ") == "a__"


def test_r1_tres_espacos_no_final():
    assert fix_spaces("a   ") == "a-"


def test_r1_quatro_espacos_no_final():
    assert fix_spaces("a    ") == "a-"


# ---------------------------------------------------------------------------
# R1 — Espaços no início (ramos de start/end com começo da string)
# ---------------------------------------------------------------------------

def test_r1_um_espaco_no_inicio():
    assert fix_spaces(" a") == "_a"


def test_r1_dois_espacos_no_inicio():
    assert fix_spaces("  a") == "__a"


def test_r1_tres_espacos_no_inicio():
    assert fix_spaces("   a") == "-a"


# ---------------------------------------------------------------------------
# R1 — Múltiplos grupos de espaços na mesma string
# ---------------------------------------------------------------------------

def test_r1_varios_grupos_de_tamanhos_diferentes():
    # "a" + 1 espaço + "b" + 2 espaços + "c" + 3 espaços + "d"
    assert fix_spaces("a b  c   d") == "a_b__c-d"


def test_r1_grupos_consecutivos_de_um_espaco():
    assert fix_spaces("a b c") == "a_b_c"


def test_r1_grupos_consecutivos_de_tres_ou_mais():
    assert fix_spaces("a   b    c") == "a-b-c"


# ---------------------------------------------------------------------------
# R1 — Caracteres que não são espaço (tabs, quebras de linha) não são tratados
# como espaço pelo código atual
# ---------------------------------------------------------------------------

def test_r1_tab_nao_e_substituido():
    assert fix_spaces("a\tb") == "a\tb"


def test_r1_newline_nao_e_substituido():
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_tab_nao_conta_como_espaco_em_sequencia():
    assert fix_spaces("a \t b") == "a_\t_b"


# ---------------------------------------------------------------------------
# R1 — Caracteres especiais e unicode preservados
# ---------------------------------------------------------------------------

def test_r1_caracteres_especiais_preservados():
    assert fix_spaces("a!@#b") == "a!@#b"


def test_r1_unicode_preservado():
    assert fix_spaces("ação máxima") == "ação_máxima"


def test_r1_digitos_preservados():
    assert fix_spaces("123 456") == "123_456"


# ---------------------------------------------------------------------------
# R1 — Entradas de tipo inválido: comportamento atual
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(123)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(["a", " ", "b"])
