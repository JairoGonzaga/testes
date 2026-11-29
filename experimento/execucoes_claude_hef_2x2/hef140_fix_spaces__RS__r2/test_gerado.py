import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos_mantem_string():
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_simples_vira_underscore():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_inicial_simples_vira_underscore():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_viram_hifen():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 - Valores-limite de contagem de espaços consecutivos (end - start)
# ---------------------------------------------------------------------------

def test_r1_zero_espacos_entre_caracteres():
    assert fix_spaces("ab") == "ab"


def test_r1_um_espaco_entre_caracteres():
    assert fix_spaces("a b") == "a_b"


def test_r1_dois_espacos_entre_caracteres_limite_inferior_de_underscore():
    # end - start == 2 -> ramo "_" * 2
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_entre_caracteres_limite_inferior_de_hifen():
    # end - start == 3 -> ramo "-"
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_entre_caracteres():
    assert fix_spaces("a    b") == "a-b"


def test_r1_muitos_espacos_entre_caracteres():
    assert fix_spaces("a          b") == "a-b"


# ---------------------------------------------------------------------------
# R1 - Espaços no início da string (laço com start/end)
# ---------------------------------------------------------------------------

def test_r1_um_espaco_inicial():
    assert fix_spaces(" a") == "_a"


def test_r1_dois_espacos_iniciais():
    assert fix_spaces("  a") == "__a"


def test_r1_tres_espacos_iniciais():
    assert fix_spaces("   a") == "-a"


# ---------------------------------------------------------------------------
# R1 - Espaços no final da string (pós-laço)
# ---------------------------------------------------------------------------

def test_r1_um_espaco_final():
    assert fix_spaces("a ") == "a_"


def test_r1_dois_espacos_finais():
    assert fix_spaces("a  ") == "a__"


def test_r1_tres_espacos_finais():
    assert fix_spaces("a   ") == "a-"


def test_r1_muitos_espacos_finais():
    assert fix_spaces("a      ") == "a-"


# ---------------------------------------------------------------------------
# R1 - Casos de borda: string vazia e apenas espaços
# ---------------------------------------------------------------------------

def test_r1_string_vazia():
    assert fix_spaces("") == ""


def test_r1_apenas_um_espaco():
    assert fix_spaces(" ") == "_"


def test_r1_apenas_dois_espacos():
    assert fix_spaces("  ") == "__"


def test_r1_apenas_tres_espacos():
    assert fix_spaces("   ") == "-"


def test_r1_apenas_muitos_espacos():
    assert fix_spaces("      ") == "-"


# ---------------------------------------------------------------------------
# R1 - Múltiplos grupos de espaços na mesma string
# ---------------------------------------------------------------------------

def test_r1_grupos_mistos_de_espacos():
    assert fix_spaces("a b  c   d") == "a_b__c-d"


def test_r1_varios_grupos_com_hifen():
    assert fix_spaces("a   b   c") == "a-b-c"


def test_r1_grupos_no_inicio_meio_e_fim():
    assert fix_spaces(" a  b   c  ") == "_a__b-c__"


# ---------------------------------------------------------------------------
# R1 - Caracteres que não são espaço (incluindo tabulação e quebra de linha)
# ---------------------------------------------------------------------------

def test_r1_tabulacao_nao_e_tratada_como_espaco():
    assert fix_spaces("a\tb") == "a\tb"


def test_r1_quebra_de_linha_nao_e_tratada_como_espaco():
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_tabulacao_entre_espacos():
    assert fix_spaces("a \t b") == "a_\t_b"


# ---------------------------------------------------------------------------
# R1 - Caracteres especiais e unicode preservados
# ---------------------------------------------------------------------------

def test_r1_caracteres_especiais_preservados():
    assert fix_spaces("a!@#b") == "a!@#b"


def test_r1_unicode_preservado_com_espaco():
    assert fix_spaces("café com leite") == "café_com_leite"


def test_r1_digitos_e_pontuacao_com_espacos():
    assert fix_spaces("1 2,  3.") == "1_2,__3."


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: erro de tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(123)
