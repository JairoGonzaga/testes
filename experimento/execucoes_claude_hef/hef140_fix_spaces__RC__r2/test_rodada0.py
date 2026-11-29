import pytest
from alvo import fix_spaces


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_sem_espacos():
    assert fix_spaces("Example") == "Example"


def test_r1_um_espaco_no_meio():
    assert fix_spaces("Example 1") == "Example_1"


def test_r1_um_espaco_no_inicio():
    assert fix_spaces(" Example 2") == "_Example_2"


def test_r1_tres_espacos_consecutivos_no_meio():
    assert fix_spaces(" Example   3") == "_Example-3"


# ---------------------------------------------------------------------------
# R1 — Entradas vazias e apenas espaços (caminhos de fim de laço)
# ---------------------------------------------------------------------------

def test_r1_string_vazia():
    assert fix_spaces("") == ""


def test_r1_apenas_um_espaco():
    # end - start == 1 no fim do laço -> "_"
    assert fix_spaces(" ") == "_"




def test_r1_apenas_tres_espacos():
    # end - start == 3 no fim do laço -> "-"
    assert fix_spaces("   ") == "-"


def test_r1_apenas_quatro_espacos():
    assert fix_spaces("    ") == "-"


# ---------------------------------------------------------------------------
# R1 — Valores-limite do número de espaços consecutivos (2 vs 3)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_espacos_entre_caracteres():
    # end - start == 0 -> caminho do else (copia o caractere)
    assert fix_spaces("ab") == "ab"


def test_r1_limite_um_espaco_entre_caracteres():
    # end - start == 1 -> "_"
    assert fix_spaces("a b") == "a_b"


def test_r1_limite_dois_espacos_entre_caracteres():
    # end - start == 2 -> "__" (ainda não é > 2)
    assert fix_spaces("a  b") == "a__b"


def test_r1_limite_tres_espacos_entre_caracteres():
    # end - start == 3 -> "-" (primeiro valor que é > 2)
    assert fix_spaces("a   b") == "a-b"


def test_r1_limite_quatro_espacos_entre_caracteres():
    assert fix_spaces("a    b") == "a-b"


# ---------------------------------------------------------------------------
# R1 — Espaços no início e no fim da string
# ---------------------------------------------------------------------------

def test_r1_inicio_com_um_espaco():
    assert fix_spaces(" a") == "_a"


def test_r1_inicio_com_dois_espacos():
    assert fix_spaces("  a") == "__a"


def test_r1_inicio_com_tres_espacos():
    assert fix_spaces("   a") == "-a"


def test_r1_fim_com_um_espaco():
    assert fix_spaces("a ") == "a_"




def test_r1_fim_com_tres_espacos():
    # Caminho do if final: end - start > 2 -> "-"
    assert fix_spaces("a   ") == "a-"


def test_r1_fim_com_quatro_espacos():
    assert fix_spaces("a    ") == "a-"


# ---------------------------------------------------------------------------
# R1 — Múltiplos grupos de espaços na mesma string
# ---------------------------------------------------------------------------

def test_r1_varios_grupos_mistos():
    # grupos: 1 espaço, 2 espaços, 3 espaços, 1 espaço
    assert fix_spaces("a b  c   d e") == "a_b__c-d_e"


def test_r1_varios_grupos_somente_grandes():
    assert fix_spaces("a   b    c") == "a-b-c"


def test_r1_varios_grupos_somente_pequenos():
    assert fix_spaces("a b c") == "a_b_c"


# ---------------------------------------------------------------------------
# R1 — Caracteres que não são espaço são preservados
# ---------------------------------------------------------------------------

def test_r1_preserva_caracteres_nao_espaco():
    assert fix_spaces("abc123!@#") == "abc123!@#"


def test_r1_tabulacao_nao_e_tratada_como_espaco():
    # O código só considera " " (espaço literal); \t é copiado como está
    assert fix_spaces("a\tb") == "a\tb"


def test_r1_tabulacao_seguida_de_espaco():
    assert fix_spaces("a\t b") == "a\t_b"


def test_r1_quebra_de_linha_nao_e_espaco():
    assert fix_spaces("a\nb") == "a\nb"


def test_r1_unicode_preservado():
    assert fix_spaces("ção acentuação") == "ção_acentuação"


# ---------------------------------------------------------------------------
# R1 — Caracteres repetidos e não-espaço consecutivos
# ---------------------------------------------------------------------------

def test_r1_caracteres_consecutivos_sem_espaco():
    assert fix_spaces("aaaa") == "aaaa"


def test_r1_espaco_entre_caracteres_repetidos():
    assert fix_spaces("aa   aa") == "aa-aa"


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # len(None) levanta TypeError
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fix_spaces(123)




@pytest.mark.parametrize("valor", [b"abc", bytearray(b"abc")])
def test_r1_bytes_levanta_type_error(valor):
    # text[i] == " " é False para int em bytes; new_text += int levanta TypeError
    with pytest.raises(TypeError):
        fix_spaces(valor)


# ---------------------------------------------------------------------------
# R1 — Determinismo e não-mutação da entrada
# ---------------------------------------------------------------------------

def test_r1_chamadas_repetidas_sao_deterministicas():
    entrada = "a   b c"
    assert fix_spaces(entrada) == fix_spaces(entrada) == "a-b_c"


def test_r1_nao_altera_a_string_original():
    entrada = " Example   3"
    fix_spaces(entrada)
    assert entrada == " Example   3"
