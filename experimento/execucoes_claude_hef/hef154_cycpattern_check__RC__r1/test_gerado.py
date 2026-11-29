import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Retorna True se b ou alguma rotação de b for substring de a.
# Exemplos oficiais da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abcd_abd_false():
    assert cycpattern_check("abcd", "abd") is False


def test_r1_exemplo_docstring_hello_ell_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_exemplo_docstring_whassup_psus_false():
    assert cycpattern_check("whassup", "psus") is False


def test_r1_exemplo_docstring_abab_baa_true():
    assert cycpattern_check("abab", "baa") is True


def test_r1_exemplo_docstring_efef_eeff_false():
    assert cycpattern_check("efef", "eeff") is False


def test_r1_exemplo_docstring_himenss_simen_true():
    assert cycpattern_check("himenss", "simen") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno True via correspondência direta (rotação 0, j = 0)
# ---------------------------------------------------------------------------

def test_r1_b_e_substring_direta_de_a_retorna_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_b_igual_a_a_retorna_true():
    assert cycpattern_check("abc", "abc") is True


def test_r1_b_no_inicio_de_a_retorna_true():
    assert cycpattern_check("abcdef", "abc") is True


def test_r1_b_no_fim_de_a_retorna_true():
    assert cycpattern_check("xyzabc", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno True via rotação (j > 0)
# ---------------------------------------------------------------------------

def test_r1_rotacao_encontrada_em_a_retorna_true():
    # "bca" é rotação de "abc" e aparece em "xbcay"
    assert cycpattern_check("xbcay", "abc") is True


def test_r1_ultima_rotacao_encontrada_retorna_true():
    # "cab" é a última rotação de "abc" (j = len(b)) e aparece em "xcaby"
    assert cycpattern_check("xcaby", "abc") is True


def test_r1_rotacao_no_inicio_de_a_retorna_true():
    assert cycpattern_check("bcadef", "abc") is True


def test_r1_rotacao_no_fim_de_a_retorna_true():
    assert cycpattern_check("defbca", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno False (nenhuma rotação encontrada)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_rotacao_presente_retorna_false():
    assert cycpattern_check("abcd", "xyz") is False


def test_r1_b_com_caracteres_fora_de_a_retorna_false():
    assert cycpattern_check("aaaa", "b") is False


def test_r1_rotacao_parcial_nao_basta_retorna_false():
    # "ab" aparece em "abcd" mas "abd" não é substring nem rotação
    assert cycpattern_check("abcd", "abd") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho (len(a) vs len(b))
# ---------------------------------------------------------------------------

def test_r1_a_igual_a_b_mesmo_conteudo_true():
    assert cycpattern_check("ab", "ab") is True


def test_r1_a_igual_a_b_rotacao_true():
    # "ba" é rotação de "ab" e len(a) == len(b)
    assert cycpattern_check("ab", "ba") is True


def test_r1_a_igual_a_b_diferente_false():
    assert cycpattern_check("ab", "ac") is False


def test_r1_b_maior_que_a_retorna_false():
    # range(len(a) - l + 1) é range(<=0) -> laço não executa
    assert cycpattern_check("ab", "abc") is False


def test_r1_b_muito_maior_que_a_retorna_false():
    assert cycpattern_check("a", "abcdef") is False


def test_r1_b_um_caractere_em_a_de_um_caractere_true():
    assert cycpattern_check("a", "a") is True


def test_r1_b_um_caractere_nao_presente_false():
    assert cycpattern_check("a", "b") is False


def test_r1_b_um_caractere_presente_em_a_maior_true():
    assert cycpattern_check("xyzq", "q") is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de vazio
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    # l = 0: a[i:i] == "" == pat[j:j] para todo i, j -> True se len(a)+1 >= 1
    assert cycpattern_check("abc", "") is True


def test_r1_a_vazio_b_vazio_retorna_true():
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    assert cycpattern_check("", "a") is False


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas (comparação exata de caracteres)
# ---------------------------------------------------------------------------

def test_r1_comparacao_sensivel_a_caixa_false():
    assert cycpattern_check("Hello", "ell") is True
    assert cycpattern_check("HELLO", "ell") is False


def test_r1_comparacao_sensivel_a_caixa_em_b_false():
    assert cycpattern_check("hello", "ELL") is False


# ---------------------------------------------------------------------------
# R1 — Caracteres repetidos e padrões periódicos
# ---------------------------------------------------------------------------

def test_r1_todos_iguais_rotacao_trivial_true():
    assert cycpattern_check("aaaa", "aa") is True


def test_r1_padrao_periodico_true():
    assert cycpattern_check("abababab", "baa") is True


def test_r1_padrao_periodico_sem_rotacao_false():
    assert cycpattern_check("efef", "eeff") is False


# ---------------------------------------------------------------------------
# R1 — Entradas com caracteres especiais e espaços
# ---------------------------------------------------------------------------

def test_r1_espacos_tratados_como_caracteres_true():
    assert cycpattern_check("a b c", "b c") is True






def test_r1_digitos_false():
    assert cycpattern_check("123456", "1357") is False


def test_r1_unicode_true():
    assert cycpattern_check("ação", "çãoa") is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_a_none_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_b_none_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_a_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


def test_r1_b_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", 123)


def test_r1_a_lista_com_b_string_levanta_typeerror():
    # len() funciona com lista, mas b + b concatena str + str; a[i:i+l] é lista
    # e pat[j:j+l] é str -> comparação retorna False sem erro
    assert cycpattern_check(["a", "b", "c"], "ab") is False


def test_r1_a_tupla_retorna_false_sem_erro():
    assert cycpattern_check(("a", "b"), "ab") is False


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Limites exatos do laço externo (i): última posição válida de início
# ---------------------------------------------------------------------------

def test_r1_limite_externo_ultima_janela_valida_true():
    # len(a) - l = última posição de início válida; a casamento só nessa janela
    assert cycpattern_check("xxxab", "ab") is True


def test_r1_limite_externo_primeira_janela_valida_true():
    assert cycpattern_check("abxxx", "ab") is True


def test_r1_limite_externo_janela_unica_true():
    # len(a) == l: apenas i = 0 é válido
    assert cycpattern_check("ba", "ab") is True


def test_r1_limite_externo_janela_unica_false():
    assert cycpattern_check("ca", "ab") is False


def test_r1_limite_externo_slice_truncado_nao_casa_false():
    # Se o laço ultrapassasse len(a) - l, slices truncados ("b", "") não
    # deveriam casar com pat de tamanho l; resultado deve permanecer False.
    assert cycpattern_check("xb", "bc") is False


def test_r1_limite_externo_b_mais_longo_que_a_false():
    # len(a) - l + 1 <= 0 -> laço externo não executa
    assert cycpattern_check("ab", "abcd") is False


# ---------------------------------------------------------------------------
# R1 — Limites exatos do laço de rotações (j): cobrir j = 0 .. l
# ---------------------------------------------------------------------------

def test_r1_limite_rotacao_j_zero_true():
    # rotação identidade (j = 0)
    assert cycpattern_check("abc", "abc") is True


def test_r1_limite_rotacao_j_ultimo_valido_true():
    # j = l - 1 produz a última rotação distinta (ex.: "cab" para "abc")
    assert cycpattern_check("cab", "abc") is True


def test_r1_limite_rotacao_j_ultimo_valido_bca_true():
    # rotação com j = l - 2
    assert cycpattern_check("bca", "abc") is True


def test_r1_limite_rotacao_j_nao_extrapola_false():
    # Garante que nenhuma janela fora do padrão rotacionado casa
    assert cycpattern_check("acb", "abc") is False


def test_r1_limite_rotacao_b_um_caractere_todas_rotacoes_true():
    assert cycpattern_check("z", "z") is True
    assert cycpattern_check("zq", "q") is True




# ---------------------------------------------------------------------------
# R1 — Combinação de limites: correspondência na última janela e última rotação
# ---------------------------------------------------------------------------

def test_r1_ultima_janela_com_ultima_rotacao_true():
    # última posição i e última rotação j simultaneamente
    assert cycpattern_check("xxcab", "abc") is True


def test_r1_primeira_janela_com_ultima_rotacao_true():
    assert cycpattern_check("cabxx", "abc") is True


def test_r1_nenhuma_janela_com_nenhuma_rotacao_false():
    assert cycpattern_check("xxxxx", "abc") is False


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Fixa o comportamento nas bordas do laço externo (i) e do laço de
# rotações (j). As mutações nas linhas 15 e 16 (+1 -> +2) são equivalentes
# ao original: os slices extras nunca casam com pat[j:j+l] de tamanho l.
# ---------------------------------------------------------------------------

def test_r1_borda_externa_janela_exata_no_fim_true():
    # correspondência exatamente na última janela de tamanho l
    assert cycpattern_check("zzzzab", "ab") is True


def test_r1_borda_externa_slice_truncado_no_fim_nao_casa_false():
    # a última janela válida é "b" (truncada se l = 2); não deve casar com "bc"
    assert cycpattern_check("xxxb", "bc") is False


def test_r1_borda_rotacao_ultima_rotacao_exata_true():
    # última rotação distinta de "abc" é "cab" (j = l - 1)
    assert cycpattern_check("qqcabqq", "abc") is True


def test_r1_borda_rotacao_nao_gera_rotacao_inexistente_false():
    # nenhuma rotação de "abc" é "acb"
    assert cycpattern_check("qqacbqq", "abc") is False


def test_r1_borda_b_igual_a_a_com_rotacao_true():
    assert cycpattern_check("bca", "bca") is True


def test_r1_borda_b_maior_que_a_por_um_false():
    assert cycpattern_check("abc", "abcd") is False
