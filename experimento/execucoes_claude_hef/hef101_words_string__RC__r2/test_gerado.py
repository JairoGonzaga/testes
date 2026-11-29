import pytest
from alvo import words_string


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_virgulas_e_espacos():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_seis_palavras_com_virgulas():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# ---------------------------------------------------------------------------
# R1 — Caminho `if not s:` (entrada vazia / falsy)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert words_string("") == []


def test_r1_none_retorna_lista_vazia():
    # `not None` é True, então o caminho de retorno antecipado é tomado
    assert words_string(None) == []


def test_r1_string_somente_espacos_nao_e_falsy_retorna_lista_vazia():
    # "   " é truthy: passa pelo laço e split() devolve []
    assert words_string("   ") == []


def test_r1_string_somente_virgulas_retorna_lista_vazia():
    assert words_string(",,,") == []


def test_r1_string_com_uma_virgula_retorna_lista_vazia():
    assert words_string(",") == []


# ---------------------------------------------------------------------------
# R1 — Laço e comparação `letter == ','` (dois lados da condição)
# ---------------------------------------------------------------------------

def test_r1_virgula_e_substituida_por_espaco_separando_palavras():
    assert words_string("a,b") == ["a", "b"]


def test_r1_virgula_seguida_de_espaco_nao_gera_palavra_vazia():
    assert words_string("a, b") == ["a", "b"]


def test_r1_multiplas_virgulas_consecutivas_sao_colapsadas():
    assert words_string("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_removida():
    assert words_string(",a b") == ["a", "b"]


def test_r1_virgula_no_fim_e_removida():
    assert words_string("a b,") == ["a", "b"]


def test_r1_caractere_que_nao_e_virgula_permanece_na_palavra():
    # Ramo `else`: letras comuns são preservadas
    assert words_string("abc") == ["abc"]


def test_r1_ponto_nao_e_separador_e_permanece_na_palavra():
    assert words_string("a.b c") == ["a.b", "c"]


def test_r1_ponto_e_virgula_nao_e_separador():
    assert words_string("a;b c") == ["a;b", "c"]


def test_r1_virgula_com_espacos_multiplos_ao_redor():
    assert words_string("a   ,   b") == ["a", "b"]


# ---------------------------------------------------------------------------
# R1 — Separação por espaços (`split()` sem argumento)
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_sao_colapsados():
    assert words_string("a    b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_no_fim_e_ignorado():
    assert words_string("   a b   ") == ["a", "b"]


def test_r1_tabulacao_e_separador_de_espaco_em_branco():
    # str.split() sem argumento trata \t como separador
    assert words_string("a\tb") == ["a", "b"]


def test_r1_quebra_de_linha_e_separador_de_espaco_em_branco():
    assert words_string("a\nb") == ["a", "b"]


def test_r1_palavra_unica_sem_separadores():
    assert words_string("Hello") == ["Hello"]


def test_r1_palavra_unica_com_virgula_no_fim():
    assert words_string("Hello,") == ["Hello"]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de conteúdo e caracteres especiais
# ---------------------------------------------------------------------------

def test_r1_um_unico_caractere_nao_virgula():
    assert words_string("x") == ["x"]


def test_r1_um_unico_caractere_virgula_retorna_vazio():
    assert words_string(",") == []


def test_r1_um_unico_espaco_retorna_vazio():
    assert words_string(" ") == []


def test_r1_unicode_e_acentos_sao_preservados():
    assert words_string("ação, coração") == ["ação", "coração"]


def test_r1_numeros_sao_preservados_como_texto():
    assert words_string("1, 2, 3") == ["1", "2", "3"]


def test_r1_maiusculas_e_minusculas_sao_preservadas():
    assert words_string("Hi, MY name") == ["Hi", "MY", "name"]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual de tipos não-string)
# ---------------------------------------------------------------------------

def test_r1_inteiro_levanta_type_error():
    # `for letter in s` falha para int, pois não é iterável
    with pytest.raises(TypeError):
        words_string(123)


def test_r1_lista_de_strings_levanta_type_error_ou_comportamento_atual():
    # Lista não-vazia é iterável; cada item (str) é concatenado como letra,
    # e `letter == ','` compara item a item. Fixa-se o resultado atual.
    assert words_string(["a", ",", "b"]) == ["a", "b"]


def test_r1_lista_vazia_retorna_lista_vazia():
    # `not []` é True: caminho de retorno antecipado
    assert words_string([]) == []


def test_r1_bytes_levanta_type_error():
    # bytes iteram como int; "".join recebe int e falha
    with pytest.raises(TypeError):
        words_string(b"a,b")
