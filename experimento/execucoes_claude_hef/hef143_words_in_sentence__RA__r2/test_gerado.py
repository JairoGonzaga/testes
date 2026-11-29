import pytest
from alvo import words_in_sentence


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_docstring():
    assert words_in_sentence("lets go for swimming") == "go for"


# ---------------------------------------------------------------------------
# R1 — Caminho: len(word) == 1 (flg = 1, nunca adicionado)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_1_e_removida():
    assert words_in_sentence("a") == ""


def test_r1_palavra_unica_tamanho_1_entre_primos_e_removida():
    assert words_in_sentence("I am a cat") == "am cat"


# ---------------------------------------------------------------------------
# R1 — Caminho: len(word) == 2 (flg pode ser 0, mas a condição `len == 2`
# força a inclusão mesmo que o laço marque flg = 1; 2 é primo)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_2_e_mantida():
    assert words_in_sentence("to") == "to"


def test_r1_tamanho_2_e_incluido_mesmo_com_laco_vazio():
    # range(2, 2) é vazio, flg permanece 0; mantido de qualquer forma
    assert words_in_sentence("go") == "go"


# ---------------------------------------------------------------------------
# R1 — Caminho: laço executa e encontra divisor (flg = 1 -> removida)
# ---------------------------------------------------------------------------

def test_r1_tamanho_4_composto_e_removido():
    assert words_in_sentence("test") == ""


def test_r1_tamanho_6_composto_e_removido():
    assert words_in_sentence("sawing") == ""


def test_r1_tamanho_9_composto_quadrado_e_removido():
    assert words_in_sentence("abcdefghi") == ""


def test_r1_tamanho_8_potencia_de_2_e_removido():
    assert words_in_sentence("abcdefgh") == ""


# ---------------------------------------------------------------------------
# R1 — Caminho: laço executa sem achar divisor (flg = 0 -> mantida)
# ---------------------------------------------------------------------------

def test_r1_tamanho_3_primo_e_mantido():
    assert words_in_sentence("cat") == "cat"


def test_r1_tamanho_5_primo_e_mantido():
    assert words_in_sentence("hello") == "hello"


def test_r1_tamanho_7_primo_e_mantido():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_r1_tamanho_11_primo_e_mantido():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


# ---------------------------------------------------------------------------
# R1 — Limites de len(word) em torno de primos e compostos pequenos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "tamanho, esperado_mantido",
    [
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (5, True),
        (6, False),
        (7, True),
        (8, False),
        (9, False),
        (10, False),
        (11, True),
        (12, False),
    ],
)
def test_r1_limites_de_tamanho_por_parametrize(tamanho, esperado_mantido):
    palavra = "a" * tamanho
    resultado = words_in_sentence(palavra)
    if esperado_mantido:
        assert resultado == palavra
    else:
        assert resultado == ""


# ---------------------------------------------------------------------------
# R1 — Ordem preservada entre palavras mantidas
# ---------------------------------------------------------------------------

def test_r1_ordem_original_e_preservada():
    # "abc"(3) primo, "abcd"(4) composto, "ab"(2) mantida, "abcde"(5) primo
    assert words_in_sentence("abc abcd ab abcde") == "abc ab abcde"


def test_r1_ordem_preservada_com_todas_mantidas():
    assert words_in_sentence("cat dog bat") == "cat dog bat"


# ---------------------------------------------------------------------------
# R1 — Saída separada por um único espaço
# ---------------------------------------------------------------------------

def test_r1_saida_separada_por_um_espaco():
    assert words_in_sentence("is go hat") == "is go hat"


# ---------------------------------------------------------------------------
# R1 — Nenhuma palavra mantida -> string vazia
# ---------------------------------------------------------------------------

def test_r1_nenhuma_palavra_valida_retorna_string_vazia():
    assert words_in_sentence("test abcd sawing") == ""


# ---------------------------------------------------------------------------
# R1 — Todas as palavras mantidas
# ---------------------------------------------------------------------------

def test_r1_todas_palavras_validas_sao_mantidas():
    assert words_in_sentence("is a go to cat") == "is go to cat"


# ---------------------------------------------------------------------------
# R1 — Entrada com uma única palavra válida (primo)
# ---------------------------------------------------------------------------

def test_r1_unica_palavra_prima_retorna_ela_mesma():
    assert words_in_sentence("hello") == "hello"


# ---------------------------------------------------------------------------
# R1 — Espaços múltiplos e extremidades (split() ignora espaços extras)
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_sao_ignorados():
    assert words_in_sentence("is    go") == "is go"


def test_r1_espacos_nas_extremidades_sao_ignorados():
    assert words_in_sentence("   is go   ") == "is go"


# ---------------------------------------------------------------------------
# R1 — Entrada vazia / só espaços (fora das constraints, comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert words_in_sentence("") == ""


def test_r1_somente_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas (contagem de letras, não o conteúdo)
# ---------------------------------------------------------------------------

def test_r1_maiusculas_nao_alteram_criterio_de_tamanho():
    assert words_in_sentence("THIS Is A TEST") == "Is"


# ---------------------------------------------------------------------------
# R1 — Palavras longas (limite superior de caracteres do domínio)
# ---------------------------------------------------------------------------

def test_r1_palavra_longa_prima_e_mantida():
    palavra = "a" * 97  # 97 é primo
    assert words_in_sentence(palavra) == palavra


def test_r1_palavra_longa_composta_e_removida():
    palavra = "a" * 100  # 100 é composto
    assert words_in_sentence(palavra) == ""
