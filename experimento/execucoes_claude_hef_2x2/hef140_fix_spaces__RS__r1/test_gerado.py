import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos():
    assert fix_spaces("Example") == "Example"


def test_r1_espaco_unico_no_meio():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_espaco_unico_no_inicio():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_no_meio():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 — Entradas degeneradas e valores-limite
# ---------------------------------------------------------------------------

def test_r1_string_vazia():
    assert fix_spaces("") == ""


def test_r1_apenas_um_caractere_nao_espaco():
    assert fix_spaces("a") == "a"


def test_r1_apenas_um_espaco():
    # end - start == 1 no fim do laço -> "_"
    assert fix_spaces(" ") == "_"


def test_r1_apenas_dois_espacos():
    # end - start == 2 no fim do laço -> "_" (limite: não é > 2)
    assert fix_spaces("  ") == "_"


def test_r1_apenas_tres_espacos():
    # end - start == 3 no fim do laço -> "-"
    assert fix_spaces("   ") == "-"


def test_r1_apenas_quatro_espacos():
    assert fix_spaces("    ") == "-"


def test_r1_somente_espacos_longos():
    assert fix_spaces(" " * 10) == "-"


# ---------------------------------------------------------------------------
# R1 — Caminhos de espaços no início e no fim
# ---------------------------------------------------------------------------

def test_r1_espacos_no_fim_um():
    assert fix_spaces("abc ") == "abc_"


def test_r1_espacos_no_fim_dois():
    assert fix_spaces("abc  ") == "abc_"


def test_r1_espacos_no_fim_tres():
    assert fix_spaces("abc   ") == "abc-"


def test_r1_espacos_no_fim_muitos():
    assert fix_spaces("abc" + " " * 7) == "abc-"


def test_r1_espacos_no_inicio_dois():
    # limite: 2 espaços -> "__" (não "-")
    assert fix_spaces("  abc") == "__abc"


def test_r1_espacos_no_inicio_tres():
    # limite: 3 espaços -> "-"
    assert fix_spaces("   abc") == "-abc"


def test_r1_espacos_no_inicio_e_no_fim():
    assert fix_spaces(" abc ") == "_abc_"


def test_r1_espacos_longos_no_inicio_e_no_fim():
    assert fix_spaces("   abc   ") == "-abc-"


# ---------------------------------------------------------------------------
# R1 — Limites de comprimento de sequência de espaços (0, 1, 2, 3)
# ---------------------------------------------------------------------------

def test_r1_zero_espacos_entre_palavras():
    assert fix_spaces("ab") == "ab"


def test_r1_um_espaco_entre_palavras():
    assert fix_spaces("a b") == "a_b"


def test_r1_dois_espacos_entre_palavras():
    # limite: end - start == 2 -> "__" (não é > 2)
    assert fix_spaces("a  b") == "a__b"


def test_r1_tres_espacos_entre_palavras():
    # limite: end - start == 3 -> "-"
    assert fix_spaces("a   b") == "a-b"


def test_r1_quatro_espacos_entre_palavras():
    assert fix_spaces("a    b") == "a-b"


def test_r1_varias_sequencias_mistas():
    # 1 espaço, 2 espaços, 3 espaços, 0 espaços
    assert fix_spaces("a b  c   d") == "a_b__c-d"


def test_r1_varias_sequencias_de_tres_ou_mais():
    assert fix_spaces("a   b    c") == "a-b-c"


def test_r1_sequencias_de_um_e_dois_alternadas():
    assert fix_spaces("a b c  d e") == "a_b_c__d_e"


# ---------------------------------------------------------------------------
# R1 — Outros caracteres (não-espaço) são preservados
# ---------------------------------------------------------------------------

def test_r1_preserva_digitos():
    assert fix_spaces("123 456") == "123_456"


def test_r1_preserva_pontuacao():
    assert fix_spaces("a, b. c!") == "a,_b._c!"


def test_r1_tabs_e_quebras_nao_sao_espacos():
    # Apenas " " é tratado; \t e \n são preservados como estão
    assert fix_spaces("a\tb") == "a\tb"
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_unicode_preservado():
    assert fix_spaces("café com leite") == "café_com_leite"


def test_r1_string_com_hifen_preexistente():
    assert fix_spaces("a-b c") == "a-b_c"


def test_r1_string_com_underscore_preexistente():
    assert fix_spaces("a_b c") == "a_b_c"


# ---------------------------------------------------------------------------
# R1 — Casos de contagem de espaços no final do laço (ramo final do código)
# ---------------------------------------------------------------------------

def test_r1_final_com_zero_espacos_pendentes():
    # Último caractere não é espaço: ramo final não adiciona nada
    assert fix_spaces("abc") == "abc"


def test_r1_final_com_um_espaco_pendente():
    assert fix_spaces("abc ") == "abc_"


def test_r1_final_com_dois_espacos_pendentes():
    assert fix_spaces("abc  ") == "abc_"


def test_r1_final_com_tres_espacos_pendentes():
    assert fix_spaces("abc   ") == "abc-"


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(123)


def test_r1_entrada_lista_levanta_type_error():
    # len() funciona em lista, mas text[i] == " " é False e concatenar str + elemento falha
    with pytest.raises(TypeError):
        fix_spaces(["a", "b"])
